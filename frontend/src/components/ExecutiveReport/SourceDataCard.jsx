function SourceDataCard({ data }) {

  if (!data) return null;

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
        Source Data
      </h3>

      {Object.entries(data).map(
        ([key, value]) => (
          <div
            key={key}
            style={{
              display: "flex",
              justifyContent:
                "space-between",
              marginBottom: "12px"
            }}
          >
            <span>
              {key}
            </span>

            <strong>
              {value}
            </strong>
          </div>
        )
      )}
    </div>
  );
}

export default SourceDataCard;