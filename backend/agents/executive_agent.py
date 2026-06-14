from backend.data_loader import (
    get_employee_data,
    get_product_data,
    get_orders_data,
    get_customer_data,
    get_support_data,
    get_reviews_data,
    get_supplier_data,
    get_projects_data,
    get_meetings_data,
    get_emails_data,
    get_documents_data,
    get_knowledge_data
)

from backend.agents.time_intelligence_agent import (
    revenue_today_analysis,
    weekly_sales_analysis,
    monthly_sales_analysis,
    quarterly_sales_analysis,
    yearly_sales_analysis
)

from backend.agents.executive_focus_agent import (
    executive_focus_analysis
)

import json

from backend.agents.foundry_agent import (
    call_foundry_agent
)

from backend.agents.root_cause_agent import (
    sales_root_cause_analysis
)

from backend.agents.document_knowledge_agent import (
    document_knowledge_analysis
)

from backend.agents.executive_focus_agent import (
    executive_focus_analysis
)

from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

from backend.routes.orders_routes import revenue_comparison
from backend.routes.reviews_routes import sentiment_comparison
from backend.routes.support_routes import support_comparison
from backend.routes.documents_routes import (
    search_documents
)
from backend.routes.knowledge_routes import (
    search_knowledge
)
import json


def generate_executive_summary():

    employee_df = get_employee_data()
    product_df = get_product_data()
    orders_df = get_orders_data()
    customer_df = get_customer_data()

    high_risk_employees = len(
        employee_df[
            employee_df["AttritionRisk"] == "High"
        ]
    )

    high_churn_customers = len(
        customer_df[
            customer_df["ChurnRisk"] == "High"
        ]
    )

    low_inventory_products = len(
        product_df[
            product_df["InventoryLevel"] < 100
        ]
    )

    total_revenue = round(
        orders_df["NetRevenue"].sum(),
        2
    )

    total_profit = round(
        orders_df["ProfitAmount"].sum(),
        2
    )

    recommendations = []

    if high_risk_employees > 300:
        recommendations.append(
            "Review employee retention strategies."
        )

    if high_churn_customers > 15000:
        recommendations.append(
            "Launch customer retention initiatives."
        )

    if low_inventory_products > 100:
        recommendations.append(
            "Review inventory replenishment plans."
        )

    return {
        "confidence_score": "High",

        "executive_summary":
            "Enterprise-wide analysis identified workforce, customer retention and inventory risks that require leadership attention.",

        "business_metrics": {
            "totalRevenue": total_revenue,
            "totalProfit": total_profit,
            "highRiskEmployees": high_risk_employees,
            "highChurnCustomers": high_churn_customers,
            "lowInventoryProducts": low_inventory_products
        },

        "recommendations": recommendations
    }


def customer_risk_investigation():

    import json

    from backend.agents.foundry_agent import (
        call_foundry_agent
    )

    print(
        "\n========== CUSTOMER INVESTIGATION STARTED ==========\n"
    )

    customers_df = get_customer_data()
    reviews_df = get_reviews_data()
    support_df = get_support_data()

    high_churn = len(
        customers_df[
            customers_df["ChurnRisk"] == "High"
        ]
    )

    negative_reviews = len(
        reviews_df[
            reviews_df["Sentiment"] == "Negative"
        ]
    )

    avg_satisfaction = round(
        support_df[
            "CustomerSatisfaction"
        ].mean(),
        2
    )

    business_data = {

        "analysis_type":
            "Customer Intelligence",

        "high_churn_customers":
            int(high_churn),

        "negative_reviews":
            int(negative_reviews),

        "average_customer_satisfaction":
            float(avg_satisfaction)
    }

    print("\nCUSTOMER DATA:\n")

    print(
        json.dumps(
            business_data,
            indent=4
        )
    )

    prompt = f"""

You are Atlas Nexus Executive Intelligence Agent.

Analyze the customer intelligence data.

Return ONLY valid JSON.

Required format:

{{
    "confidence_score": "",
    "executive_summary": "",
    "key_findings": [],
    "business_risks": [],
    "recommendations": []
}}

Customer Data:

{json.dumps(business_data, indent=4)}

"""

    print(
        "\nSENDING REQUEST TO FOUNDRY...\n"
    )

    response = call_foundry_agent(
        prompt
    )

    print(
        "\nRAW FOUNDRY RESPONSE:\n"
    )

    print(response)

    print(
        "\n========== FOUNDRY RESPONSE RECEIVED ==========\n"
    )

    try:

        parsed_response = json.loads(
            response
        )

        print(
            "\nJSON PARSING SUCCESSFUL\n"
        )

        return parsed_response

    except Exception as e:

        print(
            "\nJSON PARSING FAILED\n"
        )

        print(str(e))

        return {

            "confidence_score":
                "Low",

            "executive_summary":
                "Foundry returned a non-JSON response.",

            "raw_response":
                response
        }



def revenue_investigation():

    print(
        "\n========== REVENUE INVESTIGATION STARTED ==========\n"
    )

    orders_df = get_orders_data()
    products_df = get_product_data()
    reviews_df = get_reviews_data()
    suppliers_df = get_supplier_data()

    total_revenue = round(
        orders_df["NetRevenue"].sum(),
        2
    )

    negative_reviews = len(
        reviews_df[
            reviews_df["Sentiment"] == "Negative"
        ]
    )

    low_inventory = len(
        products_df[
            products_df["InventoryLevel"] < 50
        ]
    )

    avg_supplier_lead_time = round(
        suppliers_df[
            "AverageLeadTimeDays"
        ].mean(),
        2
    )

    business_data = {

        "analysis_type":
            "Revenue Intelligence",

        "total_revenue":
            float(total_revenue),

        "negative_reviews":
            int(negative_reviews),

        "low_inventory_products":
            int(low_inventory),

        "average_supplier_lead_time":
            float(avg_supplier_lead_time)
    }

    print("\nBUSINESS DATA:")

    print(
        json.dumps(
            business_data,
            indent=4
        )
    )

    prompt = f"""
You are Atlas Nexus Executive Intelligence Agent.

Analyze the business metrics below.

Return ONLY valid JSON.

Required format:

{{
    "confidence_score": "",
    "executive_summary": "",
    "key_findings": [],
    "business_risks": [],
    "recommendations": []
}}

Business Data:

{json.dumps(business_data, indent=4)}
"""

    print(
        "\nSENDING REQUEST TO FOUNDRY...\n"
    )

    response = call_foundry_agent(
        prompt
    )

    print(
        "\nRAW FOUNDRY RESPONSE:\n"
    )

    print(response)

    print(
        "\n========== FOUNDRY RESPONSE RECEIVED ==========\n"
    )

    try:

        parsed_response = json.loads(
            response
        )

        print(
            "\nJSON PARSING SUCCESSFUL\n"
        )

        parsed_response["raw_data"] = {

            "Revenue":
                f"${total_revenue:,.2f}",

            "Negative Reviews":
                negative_reviews,

            "Low Inventory Products":
                low_inventory,

            "Supplier Lead Time":
                f"{avg_supplier_lead_time} Days"
        }

        return parsed_response

    except Exception as e:

        print(
            "\nJSON PARSING FAILED\n"
        )

        print(str(e))

        return {

            "confidence_score":
                "Low",

            "executive_summary":
                "Foundry returned a non-JSON response.",

            "raw_response":
                response
        }




def workforce_investigation():

    print("\n========== WORKFORCE INVESTIGATION STARTED ==========\n")

    employees_df = get_employee_data()
    projects_df = get_projects_data()
    meetings_df = get_meetings_data()
    emails_df = get_emails_data()

    high_risk_employees = len(
        employees_df[
            employees_df["AttritionRisk"] == "High"
        ]
    )

    red_projects = len(
        projects_df[
            projects_df["ProjectHealth"] == "Red"
        ]
    )

    followups_required = len(
        meetings_df[
            meetings_df["FollowUpRequired"] == "Yes"
        ]
    )

    action_required_emails = len(
        emails_df[
            emails_df["ActionRequired"] == "Yes"
        ]
    )

    business_data = {
        "analysis_type": "Workforce Intelligence",
        "high_attrition_risk_employees": high_risk_employees,
        "red_health_projects": red_projects,
        "meeting_followups_required": followups_required,
        "action_required_emails": action_required_emails
    }

    print("\nWORKFORCE DATA:\n")
    print(
        json.dumps(
            business_data,
            indent=4
        )
    )

    prompt = f"""
You are a Chief Human Resources Officer and
Chief Operating Officer.

Analyze the workforce intelligence data.

Return ONLY valid JSON.

{{
    "confidence_score":"",
    "executive_summary":"",
    "key_findings":[],
    "business_risks":[],
    "recommendations":[]
}}

Workforce Data:

{json.dumps(business_data, indent=4)}
"""

    print("\nSENDING REQUEST TO FOUNDRY...\n")

    response = call_foundry_agent(
        prompt
    )

    print("\nRAW FOUNDRY RESPONSE:\n")
    print(response)

    print(
        "\n========== FOUNDRY RESPONSE RECEIVED ==========\n"
    )

    try:

        result = json.loads(response)

        print("\nJSON PARSING SUCCESSFUL\n")

        return result

    except Exception as e:

        print(
            f"\nJSON PARSING FAILED: {e}\n"
        )

        return {
            "confidence_score": "Low",
            "executive_summary":
                "Unable to generate workforce intelligence.",
            "key_findings": [],
            "business_risks": [],
            "recommendations": [
                "Review workforce data manually."
            ]
        }


def project_risk_investigation():

    print(
        "\n========== PROJECT INVESTIGATION STARTED ==========\n"
    )

    projects_df = get_projects_data()
    meetings_df = get_meetings_data()
    emails_df = get_emails_data()
    documents_df = get_documents_data()

    critical_projects = len(
        projects_df[
            projects_df["RiskLevel"] == "Critical"
        ]
    )

    red_projects = len(
        projects_df[
            projects_df["ProjectHealth"] == "Red"
        ]
    )

    followups = len(
        meetings_df[
            meetings_df["FollowUpRequired"] == "Yes"
        ]
    )

    pending_documents = len(
        documents_df[
            documents_df["ApprovalStatus"] == "Pending"
        ]
    )

    business_data = {

        "analysis_type":
            "Project Intelligence",

        "critical_projects":
            critical_projects,

        "red_health_projects":
            red_projects,

        "meeting_followups":
            followups,

        "pending_documents":
            pending_documents
    }

    print("\nPROJECT DATA:\n")

    print(
        json.dumps(
            business_data,
            indent=4
        )
    )

    prompt = f"""
You are a Chief Program Officer and PMO Director.

Analyze the project portfolio data and provide
executive-level insights.

Return ONLY valid JSON.

{{
    "confidence_score":"",
    "executive_summary":"",
    "key_findings":[],
    "business_risks":[],
    "recommendations":[]
}}

Project Data:

{json.dumps(business_data, indent=4)}
"""

    print(
        "\nSENDING REQUEST TO FOUNDRY...\n"
    )

    response = call_foundry_agent(
        prompt
    )

    print(
        "\nRAW FOUNDRY RESPONSE:\n"
    )

    print(response)

    print(
        "\n========== FOUNDRY RESPONSE RECEIVED ==========\n"
    )

    try:

        result = json.loads(response)

        print(
            "\nJSON PARSING SUCCESSFUL\n"
        )

        return result

    except Exception as e:

        print(
            f"\nJSON PARSING FAILED: {e}\n"
        )

        return {

            "confidence_score":
                "Low",

            "executive_summary":
                "Unable to generate project intelligence.",

            "key_findings": [],

            "business_risks": [],

            "recommendations": [
                "Review project portfolio manually."
            ]
        }


def executive_router(question: str):

    question = question.lower().strip()

    print(f"QUESTION RECEIVED: {question}")

    # =====================================================
    # DOCUMENT KNOWLEDGE (HR POLICIES)
    # =====================================================

    document_keywords = [
        "policy",
        "leave",
        "maternity",
        "paternity",
        "travel",
        "expense",
        "work from home",
        "remote work",
        "employee handbook"
    ]

    if any(
        keyword in question
        for keyword in document_keywords
    ):
        print(
            "DOCUMENT KNOWLEDGE ROUTE MATCHED"
        )

        return document_knowledge_analysis(
            question
        )

    # =====================================================
    # EXECUTIVE FOCUS
    # =====================================================

    if (
        "focus" in question
        or "focus today" in question
        or "what should i focus on" in question
        or "what should i focus on today" in question
        or "today priorities" in question
        or "today priority" in question
    ):

        print(
            "EXECUTIVE FOCUS ROUTE MATCHED"
        )

        return executive_focus_analysis()

    # =====================================================
    # ROOT CAUSE ANALYSIS
    # =====================================================

    if (
        "why sales" in question
        or "why revenue" in question
        or "root cause" in question
        or "sales decline" in question
        or "sales drop" in question
    ):

        return sales_root_cause_analysis()

    # =====================================================
    # DAILY SALES
    # =====================================================

    if (
        "sales today" in question
        or "revenue today" in question
        or "today sales" in question
        or "today revenue" in question
    ):

        return revenue_today_analysis()

    # =====================================================
    # WEEKLY SALES
    # =====================================================

    if (
        "this week" in question
        or "weekly" in question
        or "last week" in question
        or "sales this week" in question
    ):

        return weekly_sales_analysis()

    # =====================================================
    # MONTHLY SALES
    # =====================================================

    if (
        "this month" in question
        or "monthly" in question
        or "last month" in question
        or "sales this month" in question
    ):

        return monthly_sales_analysis()

    # =====================================================
    # QUARTERLY SALES
    # =====================================================

    if (
        "quarter" in question
        or "quarterly" in question
        or "this quarter" in question
        or "sales this quarter" in question
    ):

        return quarterly_sales_analysis()

    # =====================================================
    # YEARLY SALES
    # =====================================================

    if (
        "yearly" in question
        or "this year" in question
        or "last year" in question
        or "annual" in question
        or "sales this year" in question
    ):

        return yearly_sales_analysis()

    # =====================================================
    # CUSTOMER INTELLIGENCE
    # =====================================================

    if (
        "customer" in question
        or "churn" in question
        or "retention" in question
        or "nps" in question
    ):

        return customer_risk_investigation()

    # =====================================================
    # REVENUE INTELLIGENCE
    # =====================================================

    if (
        "revenue" in question
        or "sales" in question
        or "profit" in question
        or "growth" in question
    ):

        return revenue_investigation()

    # =====================================================
    # WORKFORCE INTELLIGENCE
    # =====================================================

    if (
        "employee" in question
        or "workforce" in question
        or "attrition" in question
        or "staff" in question
    ):

        return workforce_investigation()

    # =====================================================
    # PROJECT INTELLIGENCE
    # =====================================================

    if (
        "project" in question
        or "delivery" in question
        or "risk" in question
        or "deadline" in question
    ):

        return project_risk_investigation()

    # =====================================================
    # KNOWLEDGE BASE
    # =====================================================

    if (
        "knowledge" in question
        or "guide" in question
        or "playbook" in question
        or "article" in question
    ):

        return knowledge_investigation(
            question
        )

    # =====================================================
    # DOCUMENT REPOSITORY
    # =====================================================

    if (
        "document" in question
        or "contract" in question
        or "charter" in question
        or "framework" in question
        or "agreement" in question
        or "roadmap" in question
    ):

        return document_investigation(
            question
        )

    # =====================================================
    # DEFAULT
    # =====================================================

    return {

        "confidence_score":
            "Low",

        "executive_summary":
            "The requested business question could not be mapped to an available intelligence workflow.",

        "recommendations": [

            "Try asking about revenue analysis",

            "customer churn risk",

            "employee attrition",

            "project risk",

            "maternity leave policy",

            "work from home policy"
        ]
    }

    
def root_cause_analysis(period1, period2):

    revenue_data = revenue_comparison(period1, period2)

    review_data = sentiment_comparison(period1, period2)

    support_data = support_comparison(period1, period2)

    findings = []
    recommendations = []

    findings.append(
        f"Revenue changed by {revenue_data['percentage_change']}%"
    )

    positive1 = review_data["period1"].get("Positive", 0)
    positive2 = review_data["period2"].get("Positive", 0)

    if positive1 > 0:
        positive_change = round(
            ((positive2 - positive1) / positive1) * 100,
            2
        )
    else:
        positive_change = 0

    findings.append(
        f"Positive reviews changed by {positive_change}%"
    )

    findings.append(
        f"Support tickets changed by {support_data['changes']['tickets_change_pct']}%"
    )

    findings.append(
        f"Customer satisfaction changed by {support_data['changes']['satisfaction_change_pct']}%"
    )

    if revenue_data["percentage_change"] < 0:
        recommendations.append(
            "Investigate customer engagement trends."
        )

    if positive_change < 0:
        recommendations.append(
            "Review customer sentiment and marketing performance."
        )

    if support_data["changes"]["resolution_change_pct"] > 0:
        recommendations.append(
            "Monitor support resolution efficiency."
        )

    return {
        "confidence_score": "High",

        "period1": period1,
        "period2": period2,

        "executive_summary":
            f"Business performance comparison between {period1} and {period2} identified measurable changes in revenue, customer sentiment and support operations.",

        "key_findings": findings,

        "business_risks": [
            "Revenue decline may impact growth targets",
            "Customer engagement may be weakening",
            "Support efficiency requires monitoring"
        ],

        "recommendations": recommendations
    }


def knowledge_investigation(query):

    from backend.routes.knowledge_routes import search_knowledge

    response = search_knowledge(query)

    if isinstance(response, dict):
        results = response.get("results", [])
    else:
        results = response

    total = len(results)

    if total == 0:

        return {
            "confidence_score": "Low",
            "source": "Knowledge Base",
            "executive_summary":
                f"No knowledge articles found for '{query}'.",
            "recommendations": [
                "Try a different keyword.",
                "Use broader search terms."
            ]
        }

    approved = sum(
        1
        for r in results
        if r.get("ApprovalStatus") == "Approved"
    )

    top_article = results[0].get(
        "ArticleTitle",
        "Unknown Article"
    )

    return {

        "confidence_score": "High",

        "source":
            "Knowledge Base",

        "executive_summary":
            f"Found {total} knowledge articles related to '{query}'.",

        "key_findings": [

            f"{total} matching articles identified",

            f"{approved} approved articles found",

            f"Top matching article: {top_article}"
        ],

        "business_risks": [

            "Policy gaps may exist if articles are outdated",

            "Unreviewed knowledge may impact decision making"
        ],

        "recommendations": [

            "Review approved articles first",

            "Validate article ownership",

            "Review policy update schedules"
        ]
    }


def document_investigation(query):

    from backend.routes.documents_routes import (
        search_documents
    )

    response = search_documents(query)

    if isinstance(response, dict):
        results = response.get("results", [])
    else:
        results = response

    total = len(results)

    if total == 0:

        return {
            "confidence_score": "Low",
            "source": "Document Repository",
            "executive_summary":
                f"No documents found for '{query}'.",
            "recommendations": [
                "Try a broader search term.",
                "Verify document naming conventions.",
                "Review document repository coverage."
            ]
        }

    approved = sum(
        1
        for r in results
        if r.get("ApprovalStatus") == "Approved"
    )

    pending = sum(
        1
        for r in results
        if r.get("ApprovalStatus") == "Pending"
    )

    restricted = sum(
        1
        for r in results
        if r.get("Confidentiality") == "Restricted"
    )

    top_document = results[0].get(
        "DocumentTitle",
        "Unknown Document"
    )

    return {

        "confidence_score": "High",

        "source": "Document Repository",

        "executive_summary":
            f"Found {total} documents related to '{query}'.",

        "key_findings": [

            f"{total} matching documents identified",

            f"{approved} documents are approved",

            f"{pending} documents are pending approval",

            f"{restricted} restricted documents identified",

            f"Top matching document: {top_document}"
        ],

        "business_risks": [

            "Pending approvals may delay execution",

            "Restricted documents may require additional governance controls",

            "Outdated documentation may impact decision making"
        ],

        "recommendations": [

            "Review approved documents first",

            "Prioritize pending approvals",

            "Validate document ownership",

            "Review document update schedules"
        ]
    }