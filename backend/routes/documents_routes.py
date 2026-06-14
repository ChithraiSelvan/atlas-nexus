from fastapi import APIRouter
from backend.data_loader import get_documents_data

router = APIRouter()

@router.get("/documents/count")
def documents_count():

    df = get_documents_data()

    return {
        "total_documents": len(df)
    }


@router.get("/documents/columns")
def documents_columns():

    df = get_documents_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/documents/document-health")
def document_health():

    df = get_documents_data()

    return {

        "totalDocuments":
            len(df),

        "uniqueProjects":
            df["ProjectID"].nunique(),

        "uniqueDepartments":
            df["Department"].nunique()
    }

@router.get("/documents/type-summary")
def type_summary():

    df = get_documents_data()

    return (
        df["DocumentType"]
        .value_counts()
        .to_dict()
    )

@router.get("/documents/approval-summary")
def approval_summary():

    df = get_documents_data()

    return (
        df["ApprovalStatus"]
        .value_counts()
        .to_dict()
    )

@router.get("/documents/theme-summary")
def theme_summary():

    df = get_documents_data()

    return (
        df["StrategicTheme"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/documents/department-summary")
def department_summary():

    df = get_documents_data()

    return (
        df["Department"]
        .value_counts()
        .to_dict()
    )

@router.get("/documents/confidentiality-summary")
def confidentiality_summary():

    df = get_documents_data()

    return (
        df["Confidentiality"]
        .value_counts()
        .to_dict()
    )


@router.get("/documents/search")
def search_documents(query: str):

    df = get_documents_data()

    df["search_text"] = (
        df["DocumentTitle"].astype(str)
        + " "
        + df["DocumentType"].astype(str)
        + " "
        + df["Department"].astype(str)
        + " "
        + df["StrategicTheme"].astype(str)
        + " "
        + df["Keywords"].astype(str)
        + " "
        + df["Summary"].astype(str)
    )

    results = df[
        df["search_text"]
        .str.contains(
            query,
            case=False,
            na=False
        )
    ]

    return results.head(10).to_dict(
        orient="records"
    )