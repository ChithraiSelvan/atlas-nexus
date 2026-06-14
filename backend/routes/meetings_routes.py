from fastapi import APIRouter
from backend.data_loader import get_meetings_data

router = APIRouter()

@router.get("/meetings/count")
def meetings_count():

    df = get_meetings_data()

    return {
        "total_meetings": len(df)
    }


@router.get("/meetings/columns")
def meetings_columns():

    df = get_meetings_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/meetings/meeting-health")
def meeting_health():

    df = get_meetings_data()

    return {

        "totalMeetings":
            len(df),

        "averageDuration":
            round(
                df["DurationMinutes"].mean(),
                2
            ),

        "averageAttendees":
            round(
                df["AttendeeCount"].mean(),
                2
            )
    }

@router.get("/meetings/type-summary")
def type_summary():

    df = get_meetings_data()

    return (
        df["MeetingType"]
        .value_counts()
        .to_dict()
    )

@router.get("/meetings/department-summary")
def department_summary():

    df = get_meetings_data()

    return (
        df["Department"]
        .value_counts()
        .to_dict()
    )

@router.get("/meetings/theme-summary")
def theme_summary():

    df = get_meetings_data()

    return (
        df["StrategicTheme"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/meetings/followup-summary")
def followup_summary():

    df = get_meetings_data()

    return (
        df["FollowUpRequired"]
        .value_counts()
        .to_dict()
    )

@router.get("/meetings/outcome-summary")
def outcome_summary():

    df = get_meetings_data()

    return (
        df["MeetingOutcome"]
        .value_counts()
        .to_dict()
    )