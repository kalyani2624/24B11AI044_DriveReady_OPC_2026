
import { useState } from 'react';
import './DonationForm.css';

function DonationForm() {
  const [form, setForm] = useState({
    donor_name: '',
    food_type: 'Prepared Meals',
    quantity: '',
    unit: 'packs',
    pickup_location: '',
    available_until: ''
  });

  const [status, setStatus] = useState('');

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setStatus('Submitting...');

    try {
      const response = await fetch('http://127.0.0.1:5000/api/donations', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...form,
          quantity: Number(form.quantity)
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Could not submit donation.');
      }

      setStatus('Donation submitted successfully! Awaiting admin review.');
      setForm({
        donor_name: '',
        food_type: 'Prepared Meals',
        quantity: '',
        unit: 'packs',
        pickup_location: '',
        available_until: ''
      });
    } catch (error) {
      setStatus(error.message);
    }
  };

  return (
    <section className="donation-form-section" id="donate">
      <div className="donation-form-heading">
        <span className="tag">MAKE A DIFFERENCE</span>
        <h2>Donate Surplus Food</h2>
        <p>Share your available food with someone who needs it.</p>
      </div>

      <form className="donation-form" onSubmit={handleSubmit}>
        <label>
          Donor Name
          <input
            name="donor_name"
            value={form.donor_name}
            onChange={handleChange}
            placeholder="Enter your name"
            required
          />
        </label>

        <label>
          Food Type
          <select name="food_type" value={form.food_type} onChange={handleChange}>
            <option>Prepared Meals</option>
            <option>Packed Food</option>
            <option>Groceries</option>
            <option>Bakery Items</option>
          </select>
        </label>

        <div className="form-row">
          <label>
            Quantity
            <input
              type="number"
              name="quantity"
              min="0.1"
              step="0.1"
              value={form.quantity}
              onChange={handleChange}
              placeholder="Enter quantity"
              required
            />
          </label>

          <label>
            Unit
            <select name="unit" value={form.unit} onChange={handleChange}>
              <option value="packs">Packs</option>
              <option value="meals">Meals</option>
              <option value="kg">Kg</option>
              <option value="boxes">Boxes</option>
            </select>
          </label>
        </div>

        <label>
          Pickup Location
          <input
            name="pickup_location"
            value={form.pickup_location}
            onChange={handleChange}
            placeholder="Enter pickup location"
            required
          />
        </label>

        <label>
          Available Until
          <input
            type="datetime-local"
            name="available_until"
            value={form.available_until}
            onChange={handleChange}
            required
          />
        </label>

        <button type="submit" className="donation-submit">
          Submit Donation →
        </button>

        {status && <p className="donation-status">{status}</p>}

        <small>
          Submission does not mean approval. An authorised coordinator
          must review the donation and verify food condition.
        </small>
      </form>
    </section>
  );
}

export default DonationForm;
