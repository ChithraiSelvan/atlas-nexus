from fastapi import APIRouter
from backend.data_loader import get_knowledge_data

router = APIRouter()

@router.get("/knowledge/count")
def knowledge_count():

    df = get_knowledge_data()

    return {
        "total_articles": len(df)
    }


@router.get("/knowledge/columns")
def knowledge_columns():

    df = get_knowledge_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/knowledge/article-health")
def article_health():

    df = get_knowledge_data()

    return {

        "totalArticles":
            len(df),

        "averageUsageCount":
            round(
                df["UsageCount"].mean(),
                2
            ),

        "averageHelpfulnessScore":
            round(
                df["HelpfulnessScore"].mean(),
                2
            )
    }

@router.get("/knowledge/category-summary")
def category_summary():

    df = get_knowledge_data()

    return (
        df["Category"]
        .value_counts()
        .to_dict()
    )

@router.get("/knowledge/type-summary")
def type_summary():

    df = get_knowledge_data()

    return (
        df["ArticleType"]
        .value_counts()
        .to_dict()
    )

@router.get("/knowledge/theme-summary")
def theme_summary():

    df = get_knowledge_data()

    return (
        df["StrategicTheme"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/knowledge/department-summary")
def department_summary():

    df = get_knowledge_data()

    return (
        df["Department"]
        .value_counts()
        .to_dict()
    )

@router.get("/knowledge/approval-summary")
def approval_summary():

    df = get_knowledge_data()

    return (
        df["ApprovalStatus"]
        .value_counts()
        .to_dict()
    )

@router.get("/knowledge/sample")
def knowledge_sample():

    df = get_knowledge_data()

    return df.head(5).to_dict(
        orient="records"
    )


@router.get("/knowledge/search")
def search_knowledge(query: str):

    knowledge_df = get_knowledge_data()

    knowledge_df["search_text"] = (
        knowledge_df["ArticleTitle"].astype(str)
        + " "
        + knowledge_df["Category"].astype(str)
        + " "
        + knowledge_df["ArticleType"].astype(str)
        + " "
        + knowledge_df["Department"].astype(str)
        + " "
        + knowledge_df["StrategicTheme"].astype(str)
        + " "
        + knowledge_df["Keywords"].astype(str)
        + " "
        + knowledge_df["Summary"].astype(str)
    )

    words = query.lower().split()

    results = knowledge_df.copy()

    for word in words:
        results = results[
            results["search_text"]
            .str.contains(word, case=False, na=False)
        ]

    return results.head(10).to_dict(
        orient="records"
    )

def knowledge_agent_search(query: str):

    knowledge_df = get_knowledge_data()

    knowledge_df["search_text"] = (
        knowledge_df["ArticleTitle"].astype(str)
        + " "
        + knowledge_df["Category"].astype(str)
        + " "
        + knowledge_df["ArticleType"].astype(str)
        + " "
        + knowledge_df["Department"].astype(str)
        + " "
        + knowledge_df["StrategicTheme"].astype(str)
        + " "
        + knowledge_df["Keywords"].astype(str)
        + " "
        + knowledge_df["Summary"].astype(str)
    )


    results = knowledge_df[
        knowledge_df["search_text"]
        .str.contains(query, case=False, na=False)
    ]

    return results.head(10).to_dict(
        orient="records"
    )