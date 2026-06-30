"use client";

import Clock from "./Clock";

export default function Navbar() {
  return (
    <header className="navbar">
      <div className="navbar-left">
        <div className="pulse-indicator">
          <span className="pulse-dot"></span>
          <span>PULSE</span>
        </div>

        <span className="date">
          TUE, JUN 30, 2026
        </span>
      </div>

      <div className="navbar-center">
        <h1>PULSE</h1>

        <p>TIMED INTELLIGENCE FOR AI • TECH • HEALTHCARE</p>
      </div>

      <div className="navbar-right">
        <Clock />

        <button className="subscribe-btn">
          SUBSCRIBE
        </button>
      </div>
    </header>
  );
}