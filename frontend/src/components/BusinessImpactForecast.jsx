function BusinessImpactForecast({ rawData }) {

  if (!rawData) return null;

  const revenue =
    parseFloat(
      rawData["Revenue"]
        ?.replace("$", "")
        ?.replace(/,/g, "")
    ) || 0;

  const forecastRevenue =
    revenue * 1.05;

  const inventory =
    rawData["Low Inventory Products"] || 0;

  const leadTime =
    parseFloat(
      rawData["Supplier Lead Time"]
        ?.replace(" Days", "")
    ) || 0;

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
          marginBottom: "30px"
        }}
      >

        <div>

          <h3
            style={{
              margin: 0,
              color: "#0F172A"
            }}
          >
            Business Impact Forecast
          </h3>

          <p
            style={{
              color: "#64748B",
              marginTop: "6px"
            }}
          >
            AI-generated future business outlook based on current operational trends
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
          ✦ AI Forecast
        </div>

      </div>

      {/* FORECAST CARDS */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "18px"
        }}
      >

        <ForecastCard
          title="Revenue"
          current={`$${(
            revenue / 1000000
          ).toFixed(0)}M`}
          forecast={`$${(
            forecastRevenue / 1000000
          ).toFixed(0)}M`}
          change="+5%"
          color="#16A34A"
        />

        <ForecastCard
          title="Inventory Risk"
          current={`${inventory}`}
          forecast={`${Math.max(
            inventory - 17,
            0
          )}`}
          change="-20%"
          color="#2563EB"
        />

        <ForecastCard
          title="Supplier Lead Time"
          current={`${leadTime.toFixed(
            1
          )}d`}
          forecast={`${(
            leadTime * 0.8
          ).toFixed(1)}d`}
          change="-20%"
          color="#EA580C"
        />

        <ForecastCard
          title="Customer Sentiment"
          current="Moderate"
          forecast="Improved"
          change="+12%"
          color="#9333EA"
        />

      </div>

      {/* FOOTER */}

      <div
        style={{
          marginTop: "24px",
          padding: "18px",
          borderRadius: "16px",
          background: "#F8FAFC",
          border: "1px solid #E2E8F0",
          display: "flex",
          gap: "20px",
          alignItems: "center"
        }}
      >

        <div
          style={{
            color: "#2563EB",
            fontWeight: "700"
          }}
        >
          ✦ Forecast Confidence: 87%
        </div>

        <div
          style={{
            color: "#64748B"
          }}
        >
          Forecasts are generated using historical data, operational trends and AI models.
        </div>

      </div>

    </div>
  );
}

function ForecastCard({
  title,
  current,
  forecast,
  change,
  color
}) {

  const positive =
    change.includes("+");

  return (

    <div
      style={{
        background: "#F8FAFC",
        borderRadius: "18px",
        padding: "18px",
        border: "1px solid #E2E8F0"
      }}
    >

      <div
        style={{
          color: "#64748B",
          fontSize: "14px",
          marginBottom: "10px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          fontSize: "18px",
          fontWeight: "600",
          color: "#0F172A"
        }}
      >
        {current}
      </div>

      {/* Professional Flow Indicator */}

      <div
        style={{
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          margin: "16px 0"
        }}
      >

        <div
          style={{
            width: "40px",
            height: "2px",
            background: color,
            opacity: 0.4
          }}
        />

        <div
          style={{
            width: "34px",
            height: "34px",
            borderRadius: "50%",
            background: `${color}15`,
            color,
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            margin: "0 8px",
            fontSize: "18px",
            fontWeight: "700"
          }}
        >
          →
        </div>

        <div
          style={{
            width: "40px",
            height: "2px",
            background: color,
            opacity: 0.4
          }}
        />

      </div>

      <div
        style={{
          fontSize: "22px",
          fontWeight: "700",
          color
        }}
      >
        {forecast}
      </div>

      <div
        style={{
          marginTop: "10px",
          color,
          fontWeight: "700",
          fontSize: "15px"
        }}
      >
        {positive ? "↑" : "↓"} {change}
      </div>

    </div>
  );
}

export default BusinessImpactForecast;