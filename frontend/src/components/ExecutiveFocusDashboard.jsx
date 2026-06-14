function ExecutiveFocusDashboard({ data }) {

  return (
    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "24px",
        padding: "28px",
        marginBottom: "20px"
      }}
    >
      <h2>Today's Executive Priorities</h2>

      {data.priorities?.map((item, index) => (
        <div
          key={index}
          style={{
            marginTop: "20px",
            padding: "20px",
            border: "1px solid #E2E8F0",
            borderRadius: "16px"
          }}
        >
          <h3>{item.title}</h3>

          <p>{item.description}</p>

          <strong>
            Severity: {item.severity}
          </strong>
        </div>
      ))}
    </div>
  );
}

export default ExecutiveFocusDashboard;