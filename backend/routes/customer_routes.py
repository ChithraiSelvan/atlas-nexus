from fastapi import APIRouter
from backend.data_loader import get_customer_data

router = APIRouter()

@router.get("/customers/count")
def customer_count():

    df = get_customer_data()

    return {
        "total_customers": len(df)
    }


@router.get("/customers/columns")
def customer_columns():

    df = get_customer_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/customers/customer-health")
def customer_health():

    df = get_customer_data()

    return {
        "totalCustomers": len(df),

        "averageCustomerSatisfaction":
            round(
                df["CustomerSatisfactionScore"].mean(),
                2
            ),

        "averageNPS":
            round(
                df["NPSScore"].mean(),
                2
            ),

        "averageCustomerLifetimeValue":
            round(
                df["TotalSpend"].mean(),
                2
            )
    }


@router.get("/customers/loyalty-summary")
def loyalty_summary():

    df = get_customer_data()

    return (
        df["LoyaltyTier"]
        .value_counts()
        .to_dict()
    )

@router.get("/customers/churn-risk")
def churn_risk():

    df = get_customer_data()

    return (
        df["ChurnRisk"]
        .value_counts()
        .to_dict()
    )

@router.get("/customers/segment-summary")
def segment_summary():

    df = get_customer_data()

    return (
        df["CustomerSegment"]
        .value_counts()
        .to_dict()
    )

@router.get("/customers/channel-preference")
def channel_preference():

    df = get_customer_data()

    return (
        df["PreferredChannel"]
        .value_counts()
        .to_dict()
    )