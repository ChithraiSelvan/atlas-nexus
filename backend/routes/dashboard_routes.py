from fastapi import APIRouter
from backend.data_loader import get_employee_data
from backend.data_loader import get_customer_data
from backend.data_loader import get_support_data
from backend.data_loader import get_reviews_data
from backend.data_loader import get_supplier_data
from backend.data_loader import get_projects_data
from backend.data_loader import get_meetings_data
from backend.data_loader import get_emails_data
from backend.data_loader import get_documents_data
from backend.data_loader import get_knowledge_data

router = APIRouter()

@router.get("/dashboard/workforce-overview")
def workforce_overview():

    df = get_employee_data()

    return {
        "totalEmployees": len(df),

        "regions":
            df["Region"]
            .value_counts()
            .to_dict(),

        "departments":
            df["Department"]
            .value_counts()
            .to_dict(),

        "attritionRisk":
            df["AttritionRisk"]
            .value_counts()
            .to_dict(),

        "workModes":
            df["WorkMode"]
            .value_counts()
            .to_dict()
    }


from backend.data_loader import (
    get_employee_data,
    get_product_data,
    get_orders_data
)

@router.get("/dashboard/business-overview")
def business_overview():

    employee_df = get_employee_data()
    product_df = get_product_data()
    orders_df = get_orders_data()

    return {

        "totalEmployees":
            len(employee_df),

        "totalProducts":
            len(product_df),

        "totalOrders":
            len(orders_df),

        "totalRevenue":
            round(
                orders_df["NetRevenue"].sum(),
                2
            ),

        "totalProfit":
            round(
                orders_df["ProfitAmount"].sum(),
                2
            ),

        "averageOrderValue":
            round(
                orders_df["OrderValue"].mean(),
                2
            ),

        "highRiskEmployees":
            len(
                employee_df[
                    employee_df["AttritionRisk"] == "High"
                ]
            ),

        "lowInventoryProducts":
            len(
                product_df[
                    product_df["InventoryLevel"] < 100
                ]
            )
    }

@router.get("/dashboard/customer-overview")
def customer_overview():

    customer_df = get_customer_data()

    return {

        "totalCustomers":
            len(customer_df),

        "averageNPS":
            round(
                customer_df["NPSScore"].mean(),
                2
            ),

        "averageCustomerSatisfaction":
            round(
                customer_df["CustomerSatisfactionScore"].mean(),
                2
            ),

        "highChurnCustomers":
            len(
                customer_df[
                    customer_df["ChurnRisk"] == "High"
                ]
            ),

        "loyaltyDistribution":
            customer_df["LoyaltyTier"]
            .value_counts()
            .to_dict()
    }

    
@router.get("/dashboard/support-overview")
def support_overview():

    support_df = get_support_data()

    high_risk_tickets = len(
        support_df[
            support_df["RiskLevel"] == "High"
        ]
    )

    escalation_summary = (
        support_df["EscalationLevel"]
        .value_counts()
        .to_dict()
    )

    return {

        "totalTickets":
            len(support_df),

        "averageResolutionHours":
            round(
                support_df["ResolutionHours"].mean(),
                2
            ),

        "averageCustomerSatisfaction":
            round(
                support_df["CustomerSatisfaction"].mean(),
                2
            ),

        "escalationSummary":
            escalation_summary
}


@router.get("/dashboard/reviews-overview")
def reviews_overview():

    reviews_df = get_reviews_data()

    return {

        "totalReviews":
            len(reviews_df),

        "averageStarRating":
            round(
                reviews_df["StarRating"].mean(),
                2
            ),

        "averageSentiment":
            round(
                reviews_df["SentimentScore"].mean(),
                2
            ),

        "topTopics":
            reviews_df["TopicExtracted"]
            .value_counts()
            .head(5)
            .to_dict()
    }

@router.get("/dashboard/supplier-overview")
def supplier_overview():

    supplier_df = get_supplier_data()

    return {

        "totalSuppliers":
            len(supplier_df),

        "averageRiskScore":
            round(
                supplier_df["SupplierRiskScore"].mean(),
                2
            ),

        "averageLeadTime":
            round(
                supplier_df["AverageLeadTimeDays"].mean(),
                2
            ),

        "averageQuality":
            round(
                supplier_df["QualityScore"].mean(),
                2
            ),

        "strategicSuppliers":
            len(
                supplier_df[
                    supplier_df["StrategicSupplier"] == "Yes"
                ]
            )
    }

@router.get("/dashboard/project-overview")
def project_overview():

    projects_df = get_projects_data()

    return {

        "totalProjects":
            len(projects_df),

        "averageProgress":
            round(
                projects_df["ProgressPercent"].mean(),
                2
            ),

        "averageSuccessScore":
            round(
                projects_df["ProjectSuccessScore"].mean(),
                2
            ),

        "highRiskProjects":
            len(
                projects_df[
                    projects_df["RiskLevel"] == "High"
                ]
            ),

        "criticalProjects":
            len(
                projects_df[
                    projects_df["ExecutivePriorityScore"] >= 90
                ]
            )
    }

@router.get("/dashboard/meeting-overview")
def meeting_overview():

    meetings_df = get_meetings_data()

    return {

        "totalMeetings":
            len(meetings_df),

        "averageDuration":
            round(
                meetings_df["DurationMinutes"].mean(),
                2
            ),

        "averageAttendees":
            round(
                meetings_df["AttendeeCount"].mean(),
                2
            ),

        "followUpsRequired":
            len(
                meetings_df[
                    meetings_df["FollowUpRequired"] == "Yes"
                ]
            ),

        "executivePriorityMeetings":
            len(
                meetings_df[
                    meetings_df["ExecutivePriority"] == "Yes"
                ]
            )
    }

@router.get("/dashboard/document-overview")
def document_overview():

    documents_df = get_documents_data()

    return {

        "totalDocuments":
            len(documents_df),

        "approvedDocuments":
            len(
                documents_df[
                    documents_df["ApprovalStatus"] == "Approved"
                ]
            ),

        "pendingApprovalDocuments":
            len(
                documents_df[
                    documents_df["ApprovalStatus"] == "Pending"
                ]
            ),

        "confidentialDocuments":
            len(
                documents_df[
                    documents_df["Confidentiality"] == "Confidential"
                ]
            )
    }

@router.get("/dashboard/knowledge-overview")
def knowledge_overview():

    knowledge_df = get_knowledge_data()

    return {

        "totalArticles":
            len(knowledge_df),

        "averageHelpfulnessScore":
            round(
                knowledge_df["HelpfulnessScore"].mean(),
                2
            ),

        "approvedArticles":
            len(
                knowledge_df[
                    knowledge_df["ApprovalStatus"] == "Approved"
                ]
            ),

        "highUsageArticles":
            len(
                knowledge_df[
                    knowledge_df["UsageCount"] > 500
                ]
            )
    }