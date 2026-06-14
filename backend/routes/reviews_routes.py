from fastapi import APIRouter
from backend.data_loader import get_reviews_data
import pandas as pd

router = APIRouter()

@router.get("/reviews/count")
def reviews_count():

    df = get_reviews_data()

    return {
        "total_reviews": len(df)
    }


@router.get("/reviews/columns")
def reviews_columns():

    df = get_reviews_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/reviews/review-health")
def review_health():

    df = get_reviews_data()

    return {
        "totalReviews": len(df),

        "averageStarRating":
            round(
                df["StarRating"].mean(),
                2
            ),

        "averageSentimentScore":
            round(
                df["SentimentScore"].mean(),
                2
            ),

        "averageReviewImpact":
            round(
                df["ReviewImpactScore"].mean(),
                2
            )
    }

@router.get("/reviews/sentiment-summary")
def sentiment_summary():

    df = get_reviews_data()

    return (
        df["Sentiment"]
        .value_counts()
        .to_dict()
    )

@router.get("/reviews/rating-summary")
def rating_summary():

    df = get_reviews_data()

    return (
        df["StarRating"]
        .value_counts()
        .sort_index()
        .to_dict()
    )

@router.get("/reviews/topic-summary")
def topic_summary():

    df = get_reviews_data()

    return (
        df["TopicExtracted"]
        .value_counts()
        .head(10)
        .to_dict()
    )

@router.get("/reviews/insight-summary")
def insight_summary():

    df = get_reviews_data()

    return (
        df["AIInsightTag"]
        .value_counts()
        .head(10)
        .to_dict()
    )


@router.get("/reviews/sentiment-by-month")
def sentiment_by_month():

    df = get_reviews_data()

    df["ReviewDate"] = pd.to_datetime(
        df["ReviewDate"]
    )

    df["YearMonth"] = (
        df["ReviewDate"]
        .dt.strftime("%Y-%m")
    )

    result = (
        df.groupby(
            ["YearMonth", "Sentiment"]
        )
        .size()
        .reset_index(name="Count")
    )

    return result.to_dict(
        orient="records"
    )

@router.get("/reviews/sentiment-comparison")
def sentiment_comparison(period1: str, period2: str):

    df = get_reviews_data()

    df["ReviewDate"] = pd.to_datetime(
        df["ReviewDate"]
    )

    df["YearMonth"] = (
        df["ReviewDate"]
        .dt.strftime("%Y-%m")
    )

    period1_data = df[
        df["YearMonth"] == period1
    ]

    period2_data = df[
        df["YearMonth"] == period2
    ]

    sentiment1 = (
        period1_data["Sentiment"]
        .value_counts()
        .to_dict()
    )

    sentiment2 = (
        period2_data["Sentiment"]
        .value_counts()
        .to_dict()
    )

    return {
        "period1": sentiment1,
        "period2": sentiment2
    }