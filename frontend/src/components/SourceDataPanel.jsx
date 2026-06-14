function SourceDataPanel({ rawData, findings }) {

  if (!rawData) return null;

  return (
    <>
      <style>
        {`
          @keyframes pulseArrow {
            0% {
              transform: translateX(0px);
            }

            50% {
              transform: translateX(12px);
            }

            100% {
              transform: translateX(0px);
            }
          }

          @keyframes glowAI {
            0% {
              box-shadow:
                0 15px 40px rgba(37,99,235,0.35);
            }

            50% {
              box-shadow:
                0 20px 60px rgba(37,99,235,0.65);
            }

            100% {
              box-shadow:
                0 15px 40px rgba(37,99,235,0.35);
            }
          }
        `}
      </style>

      <div
        style={{
          background: "#FFFFFF",
          borderRadius: "24px",
          padding: "30px",
          marginBottom: "20px",
          border: "1px solid #E2E8F0",
          boxShadow:
            "0 12px 40px rgba(15,23,42,0.08)"
        }}
      >

        {/* Header */}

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
                color: "#0F172A",
                fontSize: "24px"
              }}
            >
              Source Data → AI Intelligence
            </h3>

            <p
              style={{
                color: "#64748B",
                marginTop: "8px"
              }}
            >
              How Atlas Nexus transforms enterprise data into executive decisions
            </p>
          </div>

          <div
            style={{
              background: "#DBEAFE",
              color: "#2563EB",
              padding: "10px 18px",
              borderRadius: "999px",
              fontWeight: "600"
            }}
          >
            Azure AI Foundry
          </div>

        </div>

        {/* Pipeline */}

        <div
          style={{
            display: "grid",
            gridTemplateColumns:
              "1fr 80px 180px 80px 1fr",
            gap: "15px",
            alignItems: "center"
          }}
        >

          {/* Raw Data */}

          <div>

            <h4
              style={{
                color: "#2563EB",
                marginBottom: "20px"
              }}
            >
              Raw Enterprise Data
            </h4>

            {Object.entries(rawData).map(
              ([key, value]) => (
                <div
                  key={key}
                  style={{
                    display: "flex",
                    justifyContent:
                      "space-between",
                    padding: "14px",
                    marginBottom: "12px",
                    background: "#F8FAFC",
                    borderRadius: "12px",
                    border:
                      "1px solid #E2E8F0"
                  }}
                >
                  <span
                    style={{
                      color: "#475569"
                    }}
                  >
                    {key}
                  </span>

                  <strong>
                    {value}
                  </strong>

                </div>
              )
            )}

          </div>

          {/* Arrow 1 */}

          <div
            style={{
              display: "flex",
              justifyContent: "center",
              alignItems: "center"
            }}
          >
            <div
              style={{
                fontSize: "56px",
                fontWeight: "700",
                lineHeight: "1",
                color: "#2563EB",
                animation:
                  "pulseArrow 1s infinite ease-in-out"
              }}
            >
              ➜
            </div>
          </div>

          {/* AI Engine */}

          <div
            style={{
              textAlign: "center"
            }}
          >

            <div
              style={{
                width: "120px",
                height: "120px",
                borderRadius: "50%",
                margin: "0 auto",
                background:
                  "linear-gradient(135deg,#2563EB,#1D4ED8)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                color: "white",
                fontWeight: "700",
                fontSize: "18px",
                animation:
                  "glowAI 2s infinite"
              }}
            >
              Atlas AI
            </div>

            <div
              style={{
                marginTop: "15px",
                color: "#64748B",
                fontWeight: "600"
              }}
            >
              GPT-4.1 Mini
            </div>

            <div
              style={{
                marginTop: "10px",
                color: "#94A3B8",
                fontSize: "14px"
              }}
            >
              Executive Intelligence Engine
            </div>

          </div>

          {/* Arrow 2 */}

          <div
            style={{
              display: "flex",
              justifyContent: "center",
              alignItems: "center"
            }}
          >
            <div
              style={{
                fontSize: "56px",
                fontWeight: "700",
                lineHeight: "1",
                color: "#16A34A",
                animation:
                  "pulseArrow 1s infinite ease-in-out"
              }}
            >
              ➜
            </div>
          </div>

          {/* Insights */}

          <div>

            <h4
              style={{
                color: "#16A34A",
                marginBottom: "20px"
              }}
            >
              Executive Insights
            </h4>

            {findings?.map(
              (item, index) => (
                <div
                  key={index}
                  style={{
                    background:
                      "#F0FDF4",
                    padding: "14px",
                    borderRadius: "12px",
                    marginBottom: "12px",
                    border:
                      "1px solid #BBF7D0",
                    display: "flex",
                    gap: "10px",
                    alignItems: "flex-start"
                  }}
                >
                  <span
                    style={{
                      color: "#16A34A",
                      fontWeight: "700"
                    }}
                  >
                    ✓
                  </span>

                  <span
                    style={{
                      color: "#14532D",
                      lineHeight: "1.6"
                    }}
                  >
                    {item}
                  </span>
                </div>
              )
            )}

          </div>

        </div>

      </div>
    </>
  );
}

export default SourceDataPanel;