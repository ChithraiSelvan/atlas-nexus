from fastapi import APIRouter
from backend.data_loader import get_emails_data

router = APIRouter()

@router.get("/emails/count")
def emails_count():

    df = get_emails_data()

    return {
        "total_emails": len(df)
    }


@router.get("/emails/columns")
def emails_columns():

    df = get_emails_data()

    return {
        "columns": list(df.columns)
    }


@router.get("/emails/email-health")
def email_health():

    df = get_emails_data()

    return {

        "totalEmails":
            len(df),

        "actionRequiredEmails":
            len(
                df[
                    df["ActionRequired"] == "Yes"
                ]
            )
    }

@router.get("/emails/category-summary")
def category_summary():

    df = get_emails_data()

    return (
        df["EmailCategory"]
        .value_counts()
        .to_dict()
    )

@router.get("/emails/priority-summary")
def priority_summary():

    df = get_emails_data()

    return (
        df["Priority"]
        .value_counts()
        .to_dict()
    )

@router.get("/emails/sentiment-summary")
def sentiment_summary():

    df = get_emails_data()

    return (
        df["Sentiment"]
        .value_counts()
        .to_dict()
    )

@router.get("/emails/theme-summary")
def theme_summary():

    df = get_emails_data()

    return (
        df["StrategicTheme"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/emails/department-summary")
def department_summary():

    df = get_emails_data()

    return (
        df["Department"]
        .value_counts()
        .to_dict()
    )

@router.get("/dashboard/email-overview")
def email_overview():

    emails_df = get_emails_data()

    return {

        "totalEmails":
            len(emails_df),

        "actionRequiredEmails":
            len(
                emails_df[
                    emails_df["ActionRequired"] == "Yes"
                ]
            ),

        "highPriorityEmails":
            len(
                emails_df[
                    emails_df["Priority"] == "High"
                ]
            ),

        "projectLinkedEmails":
            len(
                emails_df[
                    emails_df["ProjectID"].notna()
                ]
            )
    }