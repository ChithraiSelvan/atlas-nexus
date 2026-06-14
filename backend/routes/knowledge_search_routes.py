from fastapi import APIRouter
from backend.data_loader import (
    get_knowledge_data,
    get_documents_data
)

router = APIRouter()


@router.get("/knowledge/search")
def search_knowledge(query: str):

    knowledge_df = get_knowledge_data()

    knowledge_df["search_text"] = (
        knowledge_df["ArticleTitle"].fillna("").astype(str)
        + " "
        + knowledge_df["Category"].fillna("").astype(str)
        + " "
        + knowledge_df["Department"].fillna("").astype(str)
        + " "
        + knowledge_df["StrategicTheme"].fillna("").astype(str)
        + " "
        + knowledge_df["Keywords"].fillna("").astype(str)
        + " "
        + knowledge_df["Summary"].fillna("").astype(str)
    )

    results = knowledge_df[
        knowledge_df["search_text"]
        .str.contains(query, case=False, na=False)
    ]

    results = results.drop(
        columns=["search_text"],
        errors="ignore"
    )

    return results.head(10).to_dict(
        orient="records"
    )


@router.get("/documents/search")
def search_documents(query: str):

    documents_df = get_documents_data()

    documents_df["search_text"] = (
        documents_df["DocumentTitle"].fillna("").astype(str)
        + " "
        + documents_df["DocumentType"].fillna("").astype(str)
        + " "
        + documents_df["Department"].fillna("").astype(str)
        + " "
        + documents_df["StrategicTheme"].fillna("").astype(str)
        + " "
        + documents_df["Keywords"].fillna("").astype(str)
        + " "
        + documents_df["Summary"].fillna("").astype(str)
    )

    results = documents_df[
        documents_df["search_text"]
        .str.contains(query, case=False, na=False)
    ]

    results = results.drop(
        columns=["search_text"],
        errors="ignore"
    )

    return results.head(10).to_dict(
        orient="records"
    )