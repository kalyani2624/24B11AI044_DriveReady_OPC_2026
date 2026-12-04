
import os
import sqlite3
from pathlib import Path
from uuid import uuid4
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
from langchain_groq import ChatGroq


app = Flask(__name__)
CORS(app)


# Load Groq API key
project_root = Path(__file__).resolve().parents[3]
env_path = project_root / "Day-01" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY not found. Check Day-01/.env")


# Groq AI model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    groq_api_key=api_key,
    temperature=0.3
)


# SQLite database
DB_PATH = Path(__file__).resolve().parent / "shareplate.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS donations (
                id TEXT PRIMARY KEY,
                donor_name TEXT NOT NULL,
                food_type TEXT NOT NULL,
                quantity REAL NOT NULL,
                unit TEXT NOT NULL,
                pickup_location TEXT NOT NULL,
                available_until TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'PENDING',
                created_at TEXT NOT NULL
            )
        """)


init_db()


# Chatbot instructions
SYSTEM_PROMPT = """
You are SharePlate AI, a helpful food donation assistant.

Your responsibilities:
- Explain how SharePlate works.
- Guide donors through food donation.
- Explain donation approval.
- Answer general questions about reducing food waste.

Important rules:
- Never invent NGO or volunteer availability.
- Never claim a donation is approved unless confirmed by an authorised admin.
- Never certify food as safe.
- Recommend human verification of food condition and handling.
- Give simple, friendly and clear answers.
"""


# Chatbot API
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    try:
        response = llm.invoke(
            f"{SYSTEM_PROMPT}\n\nUser: {message}"
        )
        return jsonify({"reply": response.content})

    except Exception:
        app.logger.exception("Chatbot request failed")
        return jsonify({
            "error": "AI service is temporarily unavailable."
        }), 500


# Submit donation API
@app.route("/api/donations", methods=["POST"])
def create_donation():
    data = request.get_json(silent=True) or {}

    fields = [
        "donor_name",
        "food_type",
        "quantity",
        "unit",
        "pickup_location",
        "available_until"
    ]

    if any(not str(data.get(field, "")).strip() for field in fields):
        return jsonify({"error": "Please fill in all fields."}), 400

    try:
        quantity = float(data["quantity"])
        if quantity <= 0:
            return jsonify({"error": "Quantity must be greater than zero."}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Enter a valid quantity."}), 400

    donation_id = str(uuid4())

    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                INSERT INTO donations (
                    id, donor_name, food_type, quantity, unit,
                    pickup_location, available_until, status, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, 'PENDING', ?)
            """, (
                donation_id,
                data["donor_name"].strip(),
                data["food_type"],
                quantity,
                data["unit"],
                data["pickup_location"].strip(),
                data["available_until"],
                datetime.now().isoformat()
            ))

        return jsonify({
            "message": "Donation submitted successfully!",
            "donation_id": donation_id,
            "status": "PENDING"
        }), 201

    except sqlite3.Error:
        app.logger.exception("Donation database error")
        return jsonify({"error": "Could not save donation."}), 500


# Get all donations - Admin API
@app.route("/api/donations", methods=["GET"])
def get_donations():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("""
                SELECT * FROM donations
                ORDER BY created_at DESC
            """).fetchall()

        donations = [dict(row) for row in rows]

        return jsonify({"donations": donations}), 200

    except sqlite3.Error:
        app.logger.exception("Could not fetch donations")
        return jsonify({"error": "Could not fetch donations."}), 500


# Approve or reject donation - Admin API
@app.route("/api/donations/<donation_id>/status", methods=["PATCH"])
def update_donation_status(donation_id):
    data = request.get_json(silent=True) or {}
    new_status = data.get("status", "").upper()

    if new_status not in ["APPROVED", "REJECTED"]:
        return jsonify({
            "error": "Status must be APPROVED or REJECTED."
        }), 400

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute("""
                UPDATE donations
                SET status = ?
                WHERE id = ? AND status = 'PENDING'
            """, (new_status, donation_id))

            if cursor.rowcount == 0:
                return jsonify({
                    "error": "Donation not found or already reviewed."
                }), 404

        return jsonify({
            "message": f"Donation {new_status.lower()} successfully.",
            "status": new_status
        }), 200

    except sqlite3.Error:
        app.logger.exception("Could not update donation status")
        return jsonify({
            "error": "Could not update donation status."
        }), 500


# Health check API
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "SharePlate backend is running"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
