import SourceDataPanel from "./SourceDataPanel";
import BusinessImpactForecast from "./BusinessImpactForecast";
import ExecutiveActionCenter from "./ExecutiveActionCenter";
import AgentWorkflowTimeline from "./AgentWorkflowTimeline";
import AtlasDecisionIntelligence from "./AtlasDecisionIntelligence";
import SalesIntelligenceReport from "./SalesIntelligenceReport";
import RootCauseDashboard from "./RootCauseDashboard";
import ExecutiveFocusDashboard from "./ExecutiveFocusDashboard";
import DocumentKnowledgeDashboard from "./DocumentKnowledgeDashboard";


function ExecutiveResponse({ data }) {

  if (!data) return null;

  const confidenceRaw =
    data.confidence_score || "0.85";

  let confidencePercent = 85;

  if (typeof confidenceRaw === "string") {

    const parsed =
      parseFloat(confidenceRaw);

    if (!isNaN(parsed)) {

      confidencePercent =
        parsed <= 1
          ? Math.round(parsed * 100)
          : Math.round(parsed);
    }
  }

  return (

    <div
      id="executive-report"
      style={{
        marginTop: "30px"
      }}
    >

      {/* HEADER */}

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
        <h2
          style={{
            margin: 0,
            color: "#0F172A"
          }}
        >
          Executive Intelligence Report
        </h2>

        <p
          style={{
            marginTop: "10px",
            color: "#64748B",
            fontSize: "16px"
          }}
        >
          Powered by Azure AI Foundry + GPT-4.1 Mini
        </p>
      </div>

      {/* EXECUTIVE SUMMARY */}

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
            marginBottom: "15px"
          }}
        >
          Executive Summary
        </h3>

        <p
          style={{
            lineHeight: "1.9",
            color: "#334155",
            fontSize: "16px"
          }}
        >
          {data.executive_summary}
        </p>
      </div>

      {
        data.report_type === "daily_sales" && (
            <SalesIntelligenceReport
            data={data}
            />
        )
        }


      {
        data.report_type !== "daily_sales" && 
        data.report_type !== "root_cause_analysis" && 
        data.report_type !== "executive_focus" && 
        data.report_type !== "document_knowledge" &&
        (
            <AgentWorkflowTimeline
            question={data.user_question}
            />
        )
        }

      {/* SOURCE DATA FLOW */}

      {data.raw_data && (
        <SourceDataPanel
          rawData={data.raw_data}
          findings={data.key_findings}
        />
      )}

    {/* DASHBOARD SECTION */}

    {
    data.report_type === "root_cause_analysis" ? (

        <RootCauseDashboard
        data={data}
        />

    ) : data.report_type === "executive_focus" ? (

        <ExecutiveFocusDashboard
        data={data}
        />

    ) : data.report_type === "document_knowledge" ? (

        <DocumentKnowledgeDashboard
        data={data}
        />

    ) : (

        data.report_type === "daily_sales" ||
        data.report_type === "weekly_sales" ||
        data.report_type === "monthly_sales" ||
        data.report_type === "quarterly_sales" ||
        data.report_type === "yearly_sales"

    ) ? (

        <SalesIntelligenceReport
        data={data}
        />

    ) : (

        <>
        {data.raw_data && (
            <BusinessImpactForecast
            rawData={data.raw_data}
            />
        )}

        <AtlasDecisionIntelligence
            findings={data.key_findings}
            recommendations={data.recommendations}
            data={data}
        />
        </>
    )
    }

      {/* ACTION CENTER */}

    {/* FINDINGS + CONFIDENCE */}

    {
    data.report_type !== "document_knowledge" && (

    <div
    style={{
        display: "grid",
        gridTemplateColumns: "2fr 1fr",
        gap: "20px",
        marginBottom: "20px"
    }}
    >

    {/* KEY FINDINGS */}

    <div
        style={{
        background: "#FFFFFF",
        borderRadius: "24px",
        padding: "28px",
        border: "1px solid #E2E8F0",
        boxShadow:
            "0 12px 40px rgba(15,23,42,0.08)"
        }}
    >
        <h3
        style={{
            marginTop: 0,
            marginBottom: "20px"
        }}
        >
        Key Findings
        </h3>

        <div
        style={{
            display: "flex",
            flexDirection: "column",
            gap: "16px"
        }}
        >
        {data.key_findings?.map(
            (item, index) => (
            <div
                key={index}
                style={{
                display: "flex",
                gap: "12px",
                alignItems: "flex-start"
                }}
            >
                <div
                style={{
                    width: "8px",
                    height: "8px",
                    borderRadius: "50%",
                    background: "#2563EB",
                    marginTop: "8px",
                    flexShrink: 0
                }}
                />

                <span
                style={{
                    lineHeight: "1.8",
                    color: "#334155"
                }}
                >
                {item}
                </span>

            </div>
            )
        )}
        </div>
    </div>

    {/* AI CONFIDENCE */}

    <div
        style={{
        background:
            "linear-gradient(135deg,#2563EB,#1D4ED8)",
        color: "white",
        borderRadius: "24px",
        padding: "28px"
        }}
    >

        <h3>AI Confidence</h3>

        <h1
        style={{
            fontSize: "64px",
            margin: "10px 0 20px 0"
        }}
        >
        {confidencePercent}%
        </h1>

        <div
        style={{
            width: "100%",
            height: "10px",
            background:
            "rgba(255,255,255,0.25)",
            borderRadius: "999px",
            overflow: "hidden",
            marginBottom: "20px"
        }}
        >
        <div
            style={{
            width: `${confidencePercent}%`,
            height: "100%",
            background: "#FFFFFF"
            }}
        />
        </div>

        <div
        style={{
            fontSize: "15px",
            lineHeight: "1.9"
        }}
        >
        ✓ Multi-Source Analysis
        <br />
        ✓ Azure AI Foundry
        <br />
        ✓ GPT-4.1 Mini
        <br />
        ✓ Executive Intelligence
        </div>

    </div>

    </div>

    )
    }

    {/* BUSINESS RISKS */}

    {
    data.report_type !== "document_knowledge" && (

    <div
    style={{
        background: "#FEF2F2",
        borderRadius: "24px",
        padding: "28px",
        border: "1px solid #FECACA"
    }}
    >
    <h3
        style={{
        color: "#DC2626",
        marginTop: 0
        }}
    >
        Business Risks
    </h3>

    {data.business_risks?.map(
        (item, index) => (
        <p
            key={index}
            style={{
            lineHeight: "1.8"
            }}
        >
            • {item}
        </p>
        )
    )}
    </div>

    )
    }

    </div>

  );
}
export default ExecutiveResponse;