import DonationForm from './DonationForm';
import Chatbot from './Chatbot';
import AdminDashboard from './AdminDashboard';
import './App.css';

function App() {
  return (
    <div className="app">
      <nav className="navbar">
        <a className="logo" href="#">
          <span className="logo-icon">🥗</span> SharePlate
        </a>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#about">About</a>
          <a href="#how">How It Works</a>
          <a href="#contact">Contact</a>
        </div>

        <a href="#donate" className="nav-button">Donate Food</a>
      </nav>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <span className="tag">🌱 Together, let's reduce food waste</span>

            <h1>
              Share Food.<br />
              <span>Spread Happiness.</span>
            </h1>

            <p>
              Connect surplus food with people who need it.
              Every meal shared brings us one step closer to a
              hunger-free community.
            </p>

            <div className="hero-buttons">
              <a href="#donate" className="primary-button">
                Donate Food →
              </a>
              <a href="#how" className="secondary-button">
                Learn More
              </a>
            </div>

            <div className="hero-note">
              ❤️ Small acts of kindness can make a big difference.
            </div>
          </div>

          <div className="hero-visual">
            <div className="food-circle">🥗</div>
            <div className="floating-card">
              <span>🍱</span>
              <div>
                <strong>Share a Meal</strong>
                <small>Make someone's day better</small>
              </div>
            </div>
          </div>
        </section>

        <section className="impact" id="about">
          <div>
            <h2>Our Mission</h2>
            <p>Turning food surplus into an opportunity to help others.</p>
          </div>
          <div className="impact-item">
            <strong>01</strong>
            <span>Reduce Food Waste</span>
          </div>
          <div className="impact-item">
            <strong>02</strong>
            <span>Connect Communities</span>
          </div>
          <div className="impact-item">
            <strong>03</strong>
            <span>Share Happiness</span>
          </div>
        </section>

        <section className="how-section" id="how">
          <span className="tag">SIMPLE PROCESS</span>
          <h2>How SharePlate Works</h2>
          <p className="section-description">
            Making food donation simple, meaningful and accessible.
          </p>

          <div className="steps">
            <div className="step-card">
              <div className="step-icon">🍲</div>
              <h3>1. Donate Food</h3>
              <p>Donors share details about their available surplus food.</p>
            </div>

            <div className="step-card">
              <div className="step-icon">🤝</div>
              <h3>2. Review Request</h3>
              <p>Coordinators review donation details and possible recipients.</p>
            </div>

            <div className="step-card">
              <div className="step-icon">❤️</div>
              <h3>3. Share Happiness</h3>
              <p>Approved donations can be coordinated for collection.</p>
            </div>
          </div>
        </section>

        <DonationForm />

        <section className="contact-section" id="contact">
          <h2>Every Meal Matters.</h2>
          <p>Let's build a community where food is shared, not wasted.</p>
          <a href="mailto:shareplate@example.com">Contact SharePlate</a>
        </section>
      </main>

      <footer>
        <a className="logo" href="#">🥗 SharePlate</a>
        <p>© 2026 SharePlate. Sharing food, spreading happiness.</p>
      </footer>
      <Chatbot />
      <AdminDashboard />
    </div>
  );
}

export default App;
