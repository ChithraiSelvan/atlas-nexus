function HealthScore() {
  const score = 86;

  return (
    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "24px",
        padding: "28px",
        boxShadow: "0 12px 32px rgba(15,23,42,0.08)",
        border: "1px solid #E2E8F0",
        height: "100%"
      }}
    >
      {/* Header */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: "20px"
        }}
      >
        <h3
          style={{
            margin: 0,
            fontSize: "20px",
            fontWeight: "700",
            color: "#0F172A"
          }}
        >
          Business Health
        </h3>

        <span
          style={{
            background: "#DCFCE7",
            color: "#15803D",
            padding: "6px 12px",
            borderRadius: "999px",
            fontSize: "12px",
            fontWeight: "600"
          }}
        >
          HEALTHY
        </span>
      </div>

      {/* Main Score */}
      <div
        style={{
          textAlign: "center",
          marginBottom: "20px"
        }}
      >
        <div
          style={{
            fontSize: "54px",
            fontWeight: "800",
            lineHeight: "1",
            background:
              "linear-gradient(135deg,#22C55E,#16A34A)",
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent"
          }}
        >
          {score}
        </div>

        <div
          style={{
            fontSize: "16px",
            color: "#64748B",
            marginTop: "5px",
            fontWeight: "600"
          }}
        >
          Overall Health Score
        </div>
      </div>

      {/* Progress */}
      <div
        style={{
          marginBottom: "24px"
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            marginBottom: "8px"
          }}
        >
          <span
            style={{
              fontSize: "13px",
              color: "#64748B"
            }}
          >
            Enterprise Health Index
          </span>

          <span
            style={{
              fontWeight: "700",
              color: "#0F172A"
            }}
          >
            {score}%
          </span>
        </div>

        <div
          style={{
            height: "12px",
            background: "#E2E8F0",
            borderRadius: "999px",
            overflow: "hidden"
          }}
        >
          <div
            style={{
              width: `${score}%`,
              height: "100%",
              background:
                "linear-gradient(90deg,#22C55E,#16A34A)",
              borderRadius: "999px"
            }}
          />
        </div>
      </div>

      {/* Business Pillars */}
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "12px"
        }}
      >
        <StatusRow
          title="Revenue"
          status="Healthy"
          color="#16A34A"
          icon="↑"
        />

        <StatusRow
          title="Customers"
          status="Healthy"
          color="#16A34A"
          icon="↑"
        />

        <StatusRow
          title="Projects"
          status="At Risk"
          color="#DC2626"
          icon="↓"
        />

        <StatusRow
          title="Workforce"
          status="Stable"
          color="#2563EB"
          icon="→"
        />
      </div>
    </div>
  );
}

function StatusRow({
  title,
  status,
  color,
  icon
}) {
  return (
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        padding: "10px 14px",
        background: "#F8FAFC",
        borderRadius: "12px"
      }}
    >
      <span
        style={{
          fontWeight: "600",
          color: "#0F172A"
        }}
      >
        {title}
      </span>

      <span
        style={{
          color,
          fontWeight: "700",
          fontSize: "14px"
        }}
      >
        {icon} {status}
      </span>
    </div>
  );
}

export default HealthScore;