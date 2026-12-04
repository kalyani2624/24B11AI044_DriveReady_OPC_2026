
import { useEffect, useState } from 'react';
import './AdminDashboard.css';

function AdminDashboard() {
  const [donations, setDonations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchDonations = async () => {
    try {
      const response = await fetch('http://127.0.0.1:5000/api/donations');
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Could not load donations.');
      }

      setDonations(data.donations);
      setError('');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDonations();
  }, []);

  const updateStatus = async (id, status) => {
    try {
      const response = await fetch(
        `http://127.0.0.1:5000/api/donations/${id}/status`,
        {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ status })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Could not update status.');
      }

      fetchDonations();
    } catch (err) {
      setError(err.message);
    }
  };

  const pending = donations.filter(d => d.status === 'PENDING').length;
  const approved = donations.filter(d => d.status === 'APPROVED').length;
  const rejected = donations.filter(d => d.status === 'REJECTED').length;

  return (
    <section className="admin-dashboard" id="admin">
      <div className="admin-heading">
        <span className="tag">MANAGEMENT</span>
        <h2>Admin Dashboard</h2>
        <p>Review and manage food donation requests.</p>
      </div>

      <div className="admin-stats">
        <div className="stat-card">
          <h3>{donations.length}</h3>
          <p>Total Donations</p>
        </div>
        <div className="stat-card">
          <h3>{pending}</h3>
          <p>Pending</p>
        </div>
        <div className="stat-card">
          <h3>{approved}</h3>
          <p>Approved</p>
        </div>
        <div className="stat-card">
          <h3>{rejected}</h3>
          <p>Rejected</p>
        </div>
      </div>

      <div className="donation-list">
        <h3>Donation Requests</h3>

        {loading && <p>Loading donations...</p>}
        {error && <p className="admin-error">{error}</p>}

        {!loading && !error && donations.length === 0 && (
          <p>No donations submitted yet.</p>
        )}

        {donations.map(donation => (
          <div className="admin-donation-card" key={donation.id}>
            <div>
              <h4>{donation.donor_name}</h4>
              <p>{donation.food_type}</p>
              <p>Quantity: {donation.quantity} {donation.unit}</p>
              <p>Pickup: {donation.pickup_location}</p>
              <p>Available until: {donation.available_until}</p>
              <strong className={`status ${donation.status.toLowerCase()}`}>
                {donation.status}
              </strong>
            </div>

            {donation.status === 'PENDING' && (
              <div className="admin-actions">
                <button onClick={() => updateStatus(donation.id, 'APPROVED')}>
                  Approve
                </button>
                <button onClick={() => updateStatus(donation.id, 'REJECTED')}>
                  Reject
                </button>
              </div>
            )}
          </div>
        ))}
      </div>
    </section>
  );
}

export default AdminDashboard;
