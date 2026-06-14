from fastapi import APIRouter
from backend.data_loader import get_projects_data

router = APIRouter()

@router.get("/projects/count")
def project_count():

    df = get_projects_data()

    return {
        "total_projects": len(df)
    }


@router.get("/projects/columns")
def project_columns():

    df = get_projects_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/projects/project-health")
def project_health():

    df = get_projects_data()

    return {

        "totalProjects":
            len(df),

        "averageProgress":
            round(
                df["ProgressPercent"].mean(),
                2
            ),

        "averageSuccessScore":
            round(
                df["ProjectSuccessScore"].mean(),
                2
            ),

        "averageExecutivePriority":
            round(
                df["ExecutivePriorityScore"].mean(),
                2
            )
    }

@router.get("/projects/status-summary")
def status_summary():

    df = get_projects_data()

    return (
        df["Status"]
        .value_counts()
        .to_dict()
    )

@router.get("/projects/risk-summary")
def risk_summary():

    df = get_projects_data()

    return (
        df["RiskLevel"]
        .value_counts()
        .to_dict()
    )

@router.get("/projects/health-summary")
def health_summary():

    df = get_projects_data()

    return (
        df["ProjectHealth"]
        .value_counts()
        .to_dict()
    )

@router.get("/projects/theme-summary")
def theme_summary():

    df = get_projects_data()

    return (
        df["StrategicTheme"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/projects/department-summary")
def department_summary():

    df = get_projects_data()

    return (
        df["Department"]
        .value_counts()
        .to_dict()
    )