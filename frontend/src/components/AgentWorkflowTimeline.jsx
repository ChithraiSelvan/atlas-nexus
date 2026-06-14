function AgentWorkflowTimeline({ question }) {

  if (!question) return null;

  const getWorkflow = () => {

    const q =
      question.toLowerCase();

    if (
      q.includes("revenue") ||
      q.includes("sales") ||
      q.includes("profit")
    ) {

      return [
        "User Question Received",
        "Revenue Intent Detected",
        "Orders Dataset Selected",
        "Product Dataset Selected",
        "Supplier Dataset Selected",
        "Atlas AI Analysis",
        "Risk Identification",
        "Executive Recommendations",
        "Report Generated"
      ];
    }

    if (
      q.includes("employee") ||
      q.includes("attrition") ||
      q.includes("workforce")
    ) {

      return [
        "User Question Received",
        "Workforce Intent Detected",
        "Employee Dataset Selected",
        "Project Dataset Selected",
        "Meeting Dataset Selected",
        "Atlas AI Analysis",
        "Attrition Risk Assessment",
        "Executive Recommendations",
        "Report Generated"
      ];
    }

    if (
      q.includes("customer") ||
      q.includes("churn")
    ) {

      return [
        "User Question Received",
        "Customer Intent Detected",
        "Customer Dataset Selected",
        "Reviews Dataset Selected",
        "Support Dataset Selected",
        "Atlas AI Analysis",
        "Churn Risk Assessment",
        "Executive Recommendations",
        "Report Generated"
      ];
    }

    return [
      "User Question Received",
      "Intent Detection",
      "Dataset Selection",
      "Evidence Collection",
      "Atlas AI Analysis",
      "Executive Intelligence",
      "Recommendation Engine",
      "Decision Generation",
      "Report Generated"
    ];
  };

  const workflow =
    getWorkflow();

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

      <h3
        style={{
          marginTop: 0,
          color: "#0F172A"
        }}
      >
        Agent Reasoning Timeline
      </h3>

      <p
        style={{
          color: "#64748B",
          marginBottom: "25px"
        }}
      >
        How Atlas Nexus reasoned through your request
      </p>

      <div
        style={{
          display: "flex",
          alignItems: "center",
          overflowX: "auto",
          gap: "12px",
          paddingBottom: "10px"
        }}
      >
        {workflow.map(
          (step, index) => (

            <div
              key={index}
              style={{
                display: "flex",
                alignItems: "center"
              }}
            >

              <div
                style={{
                  minWidth: "170px",
                  background:
                    "#EFF6FF",
                  border:
                    "1px solid #BFDBFE",
                  borderRadius: "16px",
                  padding: "14px",
                  textAlign: "center"
                }}
              >
                <div
                  style={{
                    width: "30px",
                    height: "30px",
                    borderRadius: "50%",
                    background:
                      "#2563EB",
                    color: "#FFFFFF",
                    margin:
                      "0 auto 10px auto",
                    display: "flex",
                    alignItems: "center",
                    justifyContent:
                      "center",
                    fontWeight: "700"
                  }}
                >
                  {index + 1}
                </div>

                <div
                  style={{
                    fontWeight: "600",
                    color: "#0F172A",
                    fontSize: "14px"
                  }}
                >
                  {step}
                </div>
              </div>

              {index <
                workflow.length - 1 && (

                <div
                  style={{
                    fontSize: "28px",
                    color: "#2563EB",
                    margin:
                      "0 10px"
                  }}
                >
                  →
                </div>

              )}

            </div>

          )
        )}
      </div>

    </div>
  );
}

export default AgentWorkflowTimeline;