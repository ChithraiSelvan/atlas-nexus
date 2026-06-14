import { useEffect, useState } from "react";

import Header from "../components/Header";
import Hero from "../components/Hero";
import HealthScore from "../components/HealthScore";
import AskAtlas from "../components/AskAtlas";
import ExecutiveResponse from "../components/ExecutiveResponse";

import {
  getDashboardSummary
} from "../services/api";

function Dashboard() {

  const [summary, setSummary] =
    useState(null);

  const [result, setResult] =
    useState(null);

  useEffect(() => {

    async function loadData() {

      const response =
        await getDashboardSummary();

      setSummary(response.data);
    }

    loadData();

  }, []);

  if (!summary) {

    return (
      <div
        style={{
          padding: "100px",
          textAlign: "center",
          fontSize: "22px"
        }}
      >
        Loading AtlasNexus...
      </div>
    );
  }

  return (
    <div
      style={{
        width: "100%",
        minHeight: "100vh",
        background: "#F8FAFC"
      }}
    >
      <Header />

      <Hero />

      <div
        style={{
          maxWidth: "1400px",
          margin: "0 auto",
          padding: "20px 30px"
        }}
      >

        {/* KPI Cards */}

        <div
          style={{
            display: "grid",
            gridTemplateColumns:
              "repeat(4,1fr)",
            gap: "20px",
            marginBottom: "25px"
          }}
        >
          <KpiCard
            title="Revenue"
            value={`$${summary.revenue}M`}
            growth="↑ Increased"
            bg="#EEF2FF"
            color="#2563EB"
          />

          <KpiCard
            title="Customers"
            value={summary.customers}
            growth="↑ Healthy"
            bg="#ECFDF5"
            color="#16A34A"
          />

          <KpiCard
            title="Employees"
            value={summary.employees}
            growth="→ Stable"
            bg="#FEF3C7"
            color="#CA8A04"
          />

          <KpiCard
            title="Projects"
            value={summary.projects}
            growth="↓ Risk"
            bg="#FEE2E2"
            color="#DC2626"
          />
        </div>

        {/* Health + Ask Atlas */}

        <div
          style={{
            display: "grid",
            gridTemplateColumns:
              "320px 1fr",
            gap: "25px",
            alignItems: "start"
          }}
        >
          <HealthScore />

          <AskAtlas
            onResult={setResult}
          />
        </div>

        {/* Executive Intelligence */}

        <ExecutiveResponse
          data={result}
        />

      </div>
    </div>
  );
}

function KpiCard({
  title,
  value,
  growth,
  bg,
  color
}) {
  return (
    <div
      style={{
        background: bg,
        padding: "22px",
        borderRadius: "18px",
        border: "1px solid rgba(0,0,0,0.05)"
      }}
    >
      <div
        style={{
          fontSize: "14px",
          color: "#64748B",
          marginBottom: "10px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          fontSize: "32px",
          fontWeight: "700",
          color: "#0F172A"
        }}
      >
        {value}
      </div>

      <div
        style={{
          marginTop: "10px",
          color,
          fontWeight: "600"
        }}
      >
        {growth}
      </div>
    </div>
  );
}

export default Dashboard;