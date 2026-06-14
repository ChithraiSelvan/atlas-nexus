import pandas as pd

from fastapi import APIRouter

from backend.data_loader import get_support_data

router = APIRouter()

@router.get("/support/count")
def support_count():

    df = get_support_data()

    return {
        "total_tickets": len(df)
    }


@router.get("/support/columns")
def support_columns():

    df = get_support_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/support/support-health")
def support_health():

    df = get_support_data()

    return {
        "totalTickets": len(df),

        "averageResolutionHours":
            round(
                df["ResolutionHours"].mean(),
                2
            ),

        "averageCustomerSatisfaction":
            round(
                df["CustomerSatisfaction"].mean(),
                2
            ),

        "averageFeedbackScore":
            round(
                df["CustomerFeedbackScore"].mean(),
                2
            )
    }

@router.get("/support/priority-summary")
def priority_summary():

    df = get_support_data()

    return (
        df["Priority"]
        .value_counts()
        .to_dict()
    )

@router.get("/support/risk-summary")
def risk_summary():

    df = get_support_data()

    return (
        df["RiskLevel"]
        .value_counts()
        .to_dict()
    )

@router.get("/support/sla-summary")
def sla_summary():

    df = get_support_data()

    return (
        df["SLAStatus"]
        .value_counts()
        .to_dict()
    )

@router.get("/support/root-cause-summary")
def root_cause_summary():

    df = get_support_data()

    return (
        df["RootCause"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/support/escalation-sample")
def escalation_sample():

    df = get_support_data()

    return (
        df["EscalationLevel"]
        .head(20)
        .astype(str)
        .tolist()
    )

@router.get("/support/satisfaction-by-month")
def satisfaction_by_month():

    df = get_support_data()

    df["CreatedDate"] = pd.to_datetime(df["CreatedDate"])

    df["YearMonth"] = (
        df["CreatedDate"]
        .dt.strftime("%Y-%m")
    )

    result = (
        df.groupby("YearMonth")
        .agg({
            "CustomerSatisfaction": "mean",
            "ResolutionHours": "mean"
        })
        .reset_index()
    )

    return result.to_dict(
        orient="records"
    )


@router.get("/support/tickets-by-month")
def tickets_by_month():

    df = get_support_data()

    df["CreatedDate"] = pd.to_datetime(df["CreatedDate"])

    df["YearMonth"] = df["CreatedDate"].dt.strftime("%Y-%m")

    result = (
        df.groupby("YearMonth")
        .size()
        .reset_index(name="TicketCount")
    )

    return result.to_dict(orient="records")


@router.get("/support/comparison")
def support_comparison(period1: str, period2: str):

    df = get_support_data()

    df["CreatedDate"] = pd.to_datetime(
        df["CreatedDate"]
    )

    df["YearMonth"] = (
        df["CreatedDate"]
        .dt.strftime("%Y-%m")
    )

    p1 = df[df["YearMonth"] == period1]
    p2 = df[df["YearMonth"] == period2]

    tickets1 = len(p1)
    tickets2 = len(p2)

    satisfaction1 = round(
        p1["CustomerSatisfaction"].mean(), 2
    )

    satisfaction2 = round(
        p2["CustomerSatisfaction"].mean(), 2
    )

    resolution1 = round(
        p1["ResolutionHours"].mean(), 2
    )

    resolution2 = round(
        p2["ResolutionHours"].mean(), 2
    )

    return {
        "period1": {
            "tickets": tickets1,
            "satisfaction": satisfaction1,
            "resolution_hours": resolution1
        },

        "period2": {
            "tickets": tickets2,
            "satisfaction": satisfaction2,
            "resolution_hours": resolution2
        },

        "changes": {

            "tickets_change_pct": round(
                ((tickets2 - tickets1) / tickets1) * 100,
                2
            ),

            "satisfaction_change_pct": round(
                ((satisfaction2 - satisfaction1) / satisfaction1) * 100,
                2
            ),

            "resolution_change_pct": round(
                ((resolution2 - resolution1) / resolution1) * 100,
                2
            )
        }
    }