function ConfidenceCard() {

  return (
    <div
      style={{
        background:
          "linear-gradient(135deg,#2563EB,#1E40AF)",
        color: "white",
        borderRadius: "20px",
        padding: "25px"
      }}
    >
      <h3>
        AI Confidence Score
      </h3>

      <h1
        style={{
          fontSize: "64px",
          margin: "10px 0"
        }}
      >
        92%
      </h1>

      <div>
        Powered by Azure AI Foundry
      </div>

      <div
        style={{
          marginTop: "20px"
        }}
      >
        ✓ Multi-source Analysis
        <br />
        ✓ GPT-4.1 Mini
        <br />
        ✓ Executive Intelligence
      </div>
    </div>
  );
}

export default ConfidenceCard;