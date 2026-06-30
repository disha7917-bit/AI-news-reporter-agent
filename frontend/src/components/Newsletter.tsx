export default function Newsletter() {
  return (
    <section className="newsletter">

      <div className="newsletter-content">

        <span className="newsletter-label">
          DAILY INTELLIGENCE
        </span>

        <h2>
          Get each drop the moment it publishes.
        </h2>

        <p>
          Subscribe to receive curated AI, Technology and Healthcare
          intelligence directly in your inbox.
        </p>

        <div className="newsletter-tags">

          <span>⚡ AI • 08:00 AM</span>

          <span>⚙ TECH • 01:00 PM</span>

          <span>💚 HEALTH • 07:00 PM</span>

        </div>

        <div className="newsletter-form">

          <input
            type="email"
            placeholder="your@email.com"
          />

          <button>
            ACTIVATE DROPS
          </button>

        </div>

      </div>

    </section>
  );
}