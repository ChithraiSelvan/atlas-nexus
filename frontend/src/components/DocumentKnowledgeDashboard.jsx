function DocumentKnowledgeDashboard({ data }) {

  const confidence =
    Math.round(
      parseFloat(
        data.confidence_score || "0"
      ) * 100
    );

  return (

    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "20px"
      }}
    >

      {/* MAIN CARD */}

      <div
        style={{
          background: "#FFFFFF",
          borderRadius: "24px",
          padding: "30px",
          border: "1px solid #E2E8F0",
          boxShadow:
            "0 12px 40px rgba(15,23,42,0.08)"
        }}
      >

        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center"
          }}
        >

          <h2
            style={{
              margin: 0
            }}
          >
            Company Policy Intelligence
          </h2>

          <div
            style={{
              background: "#DCFCE7",
              color: "#166534",
              padding: "8px 16px",
              borderRadius: "999px",
              fontWeight: "700"
            }}
          >
            {confidence}% Confidence
          </div>

        </div>

        {/* POLICY ANSWER */}

        <div
          style={{
            marginTop: "20px",
            padding: "25px",
            borderRadius: "18px",
            background: "#EFF6FF",
            border: "1px solid #BFDBFE"
          }}
        >

          <div
            style={{
              color: "#2563EB",
              fontWeight: "700",
              marginBottom: "10px"
            }}
          >
            POLICY ANSWER
          </div>

          <div
            style={{
              fontSize: "28px",
              fontWeight: "700",
              color: "#0F172A",
              lineHeight: "1.4"
            }}
          >
            {data.answer}
          </div>

        </div>

        {/* POLICY HIGHLIGHTS */}

        {
          data.key_findings &&
          data.key_findings.length > 0 && (

            <div
              style={{
                marginTop: "20px"
              }}
            >

              <h3>
                Policy Highlights
              </h3>

              <div
                style={{
                  display: "grid",
                  gridTemplateColumns:
                    "repeat(2,1fr)",
                  gap: "15px"
                }}
              >

                {
                  data.key_findings.map(
                    (item, index) => (

                      <div
                        key={index}
                        style={{
                          background: "#F8FAFC",
                          borderRadius: "14px",
                          padding: "16px",
                          border:
                            "1px solid #E2E8F0"
                        }}
                      >
                        ✓ {item}
                      </div>

                    )
                  )
                }

              </div>

            </div>

          )
        }

      </div>

      {/* METADATA */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px"
        }}
      >

        <InfoCard
          title="Policy ID"
          value={data.policy_id || "-"}
        />

        <InfoCard
          title="Category"
          value={data.category || "-"}
        />

        <InfoCard
          title="Version"
          value={data.version || "-"}
        />

        <InfoCard
          title="Last Updated"
          value={data.last_updated || "-"}
        />

      </div>

      {/* SOURCE DOCUMENT */}

      <div
        style={{
          background: "#FFFFFF",
          borderRadius: "24px",
          padding: "25px",
          border: "1px solid #E2E8F0",
          boxShadow:
            "0 12px 40px rgba(15,23,42,0.08)"
        }}
      >

        <h3>
          Source Document
        </h3>

        <p
          style={{
            fontSize: "16px",
            fontWeight: "600"
          }}
        >
          {data.source_document}
        </p>

        <div
          style={{
            marginTop: "15px",
            padding: "15px",
            background: "#F8FAFC",
            borderRadius: "12px"
          }}
        >

          <strong>
            Knowledge Source
          </strong>

          <br />

          Atlas Nexus Internal Policy Repository

        </div>

      </div>

      {/* RELATED POLICIES */}

      {
        data.related_policies &&
        data.related_policies.length > 0 && (

          <div
            style={{
              background: "#FFFFFF",
              borderRadius: "24px",
              padding: "25px",
              border: "1px solid #E2E8F0",
              boxShadow:
                "0 12px 40px rgba(15,23,42,0.08)"
            }}
          >

            <h3>
              Related Policies
            </h3>

            {
              data.related_policies.map(
                (policy, index) => (

                  <div
                    key={index}
                    style={{
                      padding: "12px",
                      marginBottom: "10px",
                      background: "#F8FAFC",
                      borderRadius: "12px"
                    }}
                  >
                    • {policy}
                  </div>

                )
              )
            }

          </div>

        )
      }

    </div>

  );
}

function InfoCard({
  title,
  value
}) {

  return (

    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "18px",
        padding: "20px",
        border: "1px solid #E2E8F0",
        boxShadow:
          "0 4px 12px rgba(0,0,0,0.05)"
      }}
    >

      <div
        style={{
          color: "#64748B",
          fontSize: "14px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          marginTop: "8px",
          fontWeight: "700",
          fontSize: "18px",
          color: "#0F172A"
        }}
      >
        {value}
      </div>

    </div>

  );
}

export default DocumentKnowledgeDashboard;