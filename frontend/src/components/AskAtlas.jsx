import { useState } from "react";
import { askAtlas } from "../services/api";

function AskAtlas({ onResult }) {

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");

  const [category, setCategory] =
    useState("Sales Intelligence");

  const exampleQuestions = {

    "Sales Intelligence": [

      "Why sales dropped?",
      "How was sales today?",
      "How was sales this week?",
      "Why revenue changed this week?",
      "How was sales this month?",
      "How was sales this quarter?",
      "How was sales this year?"
    ],

    "Customer Intelligence": [

      "Why are customers leaving?",
      "Which customers are at risk?",
      "What is customer satisfaction?"
    ],

    "Workforce Intelligence": [

      "Why are employees leaving?",
      "Who has high attrition risk?",
      "Which departments have retention issues?",
      "What is workforce productivity?"
    ],

    "Project Intelligence": [

      "Which projects are at risk?",
      "Which projects are delayed?",
      "Which projects are red health?",
      "What project requires executive attention?"
    ],

    "Company Policy Intelligence": [

      "What is maternity leave policy?",
      "What is paternity leave policy?",
      "What is annual leave policy?",
      "How many sick leaves are allowed?",
      "What is the work from home policy?",
      "What is the remote work policy?",
      "What is the travel policy?",
      "How do I claim expenses?",
      "What is the employee handbook?",
      "Who approves international travel?",
      "What expenses are not reimbursable?",
      "How long do employees have to submit expenses?",
      "Who can approve fully remote work?",
      "Does Atlas Nexus reimburse internet expenses?"
    ],

    "Executive Decision Intelligence": [

      "What should I focus on today?",
      "What are the biggest business risks?"
    ]
  };

  const handleAnalyze = async () => {

    if (!question.trim()) return;

    try {

      setLoading(true);

      setStatus(
        "Gathering enterprise data..."
      );

      setTimeout(() => {

        setStatus(
          "Analyzing with Atlas AI..."
        );

      }, 1000);

      setTimeout(() => {

        setStatus(
          "Generating executive insights..."
        );

      }, 2000);

      const response =
        await askAtlas(question);

      onResult({

        ...response.data,

        user_question:
          question

      });

      setTimeout(() => {

        const section =
          document.getElementById(
            "executive-report"
          );

        if (section) {

          section.scrollIntoView({

            behavior: "smooth",

            block: "start"

          });

        }

      }, 300);

    } catch (error) {

      console.error(error);

      alert(
        "Unable to connect to AtlasNexus."
      );

    } finally {

      setLoading(false);

      setStatus("");

    }
  };

  return (

    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "24px",
        padding: "24px",
        boxShadow:
          "0 10px 30px rgba(0,0,0,0.08)"
      }}
    >

      <h2
        style={{
          marginBottom: "10px"
        }}
      >
        Ask Atlas Nexus
      </h2>

      <p
        style={{
          color: "#64748B",
          marginBottom: "20px"
        }}
      >
        AI-powered executive intelligence,
        business analytics and company knowledge.
      </p>

      <select
        value={category}
        onChange={(e) =>
          setCategory(e.target.value)
        }
        style={{
          width: "100%",
          padding: "14px",
          borderRadius: "12px",
          border: "1px solid #CBD5E1",
          marginBottom: "15px",
          fontSize: "14px"
        }}
      >

        <option>
          Sales Intelligence
        </option>

        <option>
          Customer Intelligence
        </option>

        <option>
          Workforce Intelligence
        </option>

        <option>
          Project Intelligence
        </option>

        <option>
          Company Policy Intelligence
        </option>

        <option>
          Executive Decision Intelligence
        </option>

      </select>

      <input
        type="text"
        placeholder="Ask Atlas Nexus..."
        value={question}
        onChange={(e) =>
          setQuestion(e.target.value)
        }
        onKeyDown={(e) => {

          if (e.key === "Enter") {

            handleAnalyze();

          }

        }}
        style={{
          width: "100%",
          padding: "14px",
          borderRadius: "12px",
          border: "1px solid #CBD5E1",
          fontSize: "15px",
          boxSizing: "border-box"
        }}
      />

      <button
        onClick={handleAnalyze}
        disabled={loading}
        style={{
          marginTop: "15px",
          padding: "14px 28px",
          border: "none",
          borderRadius: "12px",
          background:
            loading
              ? "#94A3B8"
              : "#2563EB",
          color: "white",
          cursor: "pointer",
          fontWeight: "600"
        }}
      >
        {
          loading
            ? "Analyzing..."
            : "Analyze"
        }
      </button>

      {loading && (

        <div
          style={{
            marginTop: "18px",
            padding: "14px",
            background: "#EFF6FF",
            borderRadius: "12px",
            border:
              "1px solid #BFDBFE"
          }}
        >

          <div
            style={{
              fontWeight: "600",
              color: "#2563EB",
              marginBottom: "6px"
            }}
          >
            Atlas AI Working...
          </div>

          <div
            style={{
              color: "#475569",
              fontSize: "14px"
            }}
          >
            {status}
          </div>

        </div>

      )}

      <div
        style={{
          marginTop: "25px"
        }}
      >

        <h3
          style={{
            marginBottom: "12px"
          }}
        >
          Suggested Questions
        </h3>

        <div
          style={{
            display: "flex",
            flexWrap: "wrap",
            gap: "10px"
          }}
        >

          {
            exampleQuestions[
              category
            ].map(
              (
                item,
                index
              ) => (

                <button
                  key={index}
                  onClick={() =>
                    setQuestion(item)
                  }
                  style={{
                    padding:
                      "10px 14px",
                    borderRadius:
                      "999px",
                    border:
                      "1px solid #CBD5E1",
                    background:
                      "#F8FAFC",
                    cursor:
                      "pointer",
                    fontSize:
                      "13px",
                    color:
                      "#334155"
                  }}
                >
                  {item}
                </button>

              )
            )
          }

        </div>

      </div>

    </div>

  );
}

export default AskAtlas;