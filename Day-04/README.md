# Day 4 — Agent Tools and Google Sheets

## Objective

Connect the SharePlate agent to well-defined tools and practise validating and storing structured records.

## Tools

- `search_recipients`: searches authorised NGO and volunteer records.
- `validate_donation`: checks that required donation fields are present and valid.
- `save_donation_request`: records a donation request after the required confirmation and consent.

## Concepts

- Function calling and the `@tool` decorator.
- Tool names, descriptions, type hints and validation.
- Pydantic models for structured data.
- Google Sheets access and row insertion.
- Handling missing inputs, API errors and rate limits.

## Donation record fields

A donation record may include donation ID, donor organisation, food category, quantity, preparation time, pickup location, available-until time and status. Recipient records may include organisation name, service location, stated capacity, accepted categories, availability and last verification time.

## Run

1. Install the dependencies listed in the source file.
2. Configure the required API key securely.
3. Authorise Google Sheets access if the exercise uses a Sheet.
4. Add only sample or authorised records with the expected column names.
5. Test valid, incomplete and invalid donation requests.

## Safety

A successful schema validation does not mean that food is safe. Food condition and recipient suitability require human verification. Do not automatically confirm a collection.

## pydantic 
Pydantic is a Python library used to validate data based on the rules we define.

Pydantic = Checks whether donation data is valid.

## google spread sheet
Google Sheets integration means connecting Python code to a Google Sheet so that the program can:
- Store donation records as rows.
- Read existing donation records.
- Display saved donation details.

Authenticate → Authorize → Open/Create Sheet → Store Records