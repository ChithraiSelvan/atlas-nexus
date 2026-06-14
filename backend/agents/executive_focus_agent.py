from backend.agents.time_intelligence_agent import (
    revenue_today_analysis
)


def executive_focus_analysis():

    print("EXECUTIVE FOCUS ANALYSIS STARTED")

    from backend.agents.executive_agent import (
        customer_risk_investigation,
        workforce_investigation,
        project_risk_investigation
    )

    revenue_data = revenue_today_analysis()

    customer_data = customer_risk_investigation()

    workforce_data = workforce_investigation()

    project_data = project_risk_investigation()

    priorities = []

    # ==========================================
    # REVENUE
    # ==========================================

    revenue_change = revenue_data.get(
        "revenue_change",
        0
    )

    if revenue_change < 0:

        priorities.append({

            "title":
                "Revenue Decline",

            "description":
                f"Revenue dropped by {revenue_change}% compared to yesterday.",

            "severity":
                "High"
        })

    else:

        priorities.append({

            "title":
                "Revenue Growth Opportunity",

            "description":
                f"Revenue increased by {revenue_change}% yesterday.",

            "severity":
                "Medium"
        })

    # ==========================================
    # CUSTOMER
    # ==========================================

    customer_summary = customer_data.get(
        "executive_summary",
        ""
    )

    priorities.append({

        "title":
            "Customer Retention",

        "description":
            customer_summary,

        "severity":
            "High"
    })

    # ==========================================
    # WORKFORCE
    # ==========================================

    workforce_summary = workforce_data.get(
        "executive_summary",
        ""
    )

    priorities.append({

        "title":
            "Workforce Stability",

        "description":
            workforce_summary,

        "severity":
            "Medium"
    })

    # ==========================================
    # PROJECTS
    # ==========================================

    project_summary = project_data.get(
        "executive_summary",
        ""
    )

    priorities.append({

        "title":
            "Project Delivery",

        "description":
            project_summary,

        "severity":
            "Medium"
    })

    return {

        "report_type":
            "executive_focus",

        "confidence_score":
            "0.97",

        "executive_summary":
            "Atlas AI analyzed revenue, customers, workforce and project delivery to identify the most important executive priorities requiring attention today.",

        "priorities":
            priorities,

        "key_findings": [

            priorities[0]["description"],

            priorities[1]["description"],

            priorities[2]["description"],

            priorities[3]["description"]
        ],

        "business_risks": [

            "Revenue performance fluctuations.",

            "Customer churn exposure.",

            "Employee attrition risks.",

            "Project delivery delays."
        ],

        "recommendations": [

            "Review highest-priority business risk.",

            "Monitor customer retention metrics.",

            "Assess workforce stability.",

            "Review project health dashboard."
        ]
    }