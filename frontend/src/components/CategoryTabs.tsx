"use client";

import { useState } from "react";

const tabs = ["ALL DROPS", "AI", "TECH", "HEALTH"];

export default function CategoryTabs() {
  const [active, setActive] = useState("ALL DROPS");

  return (
    <div className="category-tabs">
      {tabs.map((tab) => (
        <button
          key={tab}
          className={active === tab ? "tab active" : "tab"}
          onClick={() => setActive(tab)}
        >
          {tab}
        </button>
      ))}
    </div>
  );
}