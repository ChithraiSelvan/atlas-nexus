function AIInsightsCard({ findings }) {

  if (!findings) return null;

  return (
    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "20px",
        padding: "25px",
        border: "1px solid #E2E8F0"
      }}
    >
      <h3
        style={{
          marginBottom: "20px"
        }}
      >
        AI Intelligence
      </h3>

      {findings.map(
        (item, index) => (
          <div
            key={index}
            style={{
              marginBottom: "15px",
              color: "#334155"
            }}
          >
            ✓ {item}
          </div>
        )
      )}
    </div>
  );
}

export default AIInsightsCard;