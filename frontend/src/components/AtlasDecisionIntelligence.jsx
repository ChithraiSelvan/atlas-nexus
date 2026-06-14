function AtlasDecisionIntelligence({
  findings = [],
  recommendations = [],
  data = {}
}) {

  const signal =
    findings[1] ||
    "Business signal detected";

  const risk =
    data?.risk_title ||
    "Business Risk";

  const action =
    recommendations[0] ||
    "Executive action recommended";

  const outcome =
    data?.expected_outcome ||
    "Business Improvement";

  return (

    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "24px",
        padding: "28px",
        marginBottom: "20px",
        border: "1px solid #E2E8F0",
        boxShadow:
          "0 12px 40px rgba(15,23,42,0.08)"
      }}
    >

      {/* HEADER */}

      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: "25px"
        }}
      >
        <div>

          <h3
            style={{
              margin: 0,
              color: "#0F172A"
            }}
          >
            Atlas AI Decision Intelligence
          </h3>

          <p
            style={{
              marginTop: "6px",
              color: "#64748B"
            }}
          >
            How Atlas AI transformed business signals into executive decisions
          </p>

        </div>

        <div
          style={{
            background: "#DBEAFE",
            color: "#2563EB",
            padding: "10px 16px",
            borderRadius: "999px",
            fontWeight: "600"
          }}
        >
          Foundry Reasoning Agent
        </div>

      </div>

      {/* FLOW */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "1fr 80px 1fr 80px 1fr 80px 1fr",
          alignItems: "center",
          gap: "10px"
        }}
      >

        {/* SIGNAL */}

        <DecisionCard
          title="Signal Detected"
          value={signal}
          color="#2563EB"
          bg="#EFF6FF"
        />

        <Arrow />

        {/* RISK */}

        <DecisionCard
          title="Risk Identified"
          value={risk}
          color="#DC2626"
          bg="#FEF2F2"
        />

        <Arrow />

        {/* ACTION */}

        <DecisionCard
          title="Recommended Action"
          value={action}
          color="#EA580C"
          bg="#FFF7ED"
        />

        <Arrow />

        {/* OUTCOME */}

        <DecisionCard
          title="Expected Outcome"
          value={outcome}
          color="#16A34A"
          bg="#F0FDF4"
        />

      </div>

    </div>
  );
}

function Arrow() {

  return (

    <div
      style={{
        display: "flex",
        justifyContent: "center"
      }}
    >
      <div
        style={{
          width: "60px",
          height: "4px",
          background:
            "linear-gradient(90deg,#2563EB,#60A5FA)",
          borderRadius: "999px",
          position: "relative"
        }}
      >
        <div
          style={{
            position: "absolute",
            right: "-8px",
            top: "-6px",
            color: "#2563EB",
            fontSize: "18px",
            fontWeight: "700"
          }}
        >
          ▶
        </div>
      </div>
    </div>

  );
}

function DecisionCard({
  title,
  value,
  color,
  bg
}) {

  return (

    <div
      style={{
        background: bg,
        borderRadius: "18px",
        padding: "18px",
        border:
          `1px solid ${color}30`,
        minHeight: "170px"
      }}
    >

      <div
        style={{
          fontSize: "13px",
          color,
          fontWeight: "700",
          marginBottom: "14px",
          textTransform:
            "uppercase",
          letterSpacing: "0.5px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          color: "#0F172A",
          fontSize: "18px",
          fontWeight: "600",
          lineHeight: "1.7"
        }}
      >
        {value}
      </div>

    </div>

  );
}

export default AtlasDecisionIntelligence;