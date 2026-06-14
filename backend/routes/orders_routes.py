from fastapi import APIRouter
from backend.data_loader import get_orders_data
import pandas as pd

router = APIRouter()

@router.get("/orders/count")
def order_count():

    df = get_orders_data()

    return {
        "total_orders": len(df)
    }


@router.get("/orders/columns")
def order_columns():

    df = get_orders_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/orders/revenue-summary")
def revenue_summary():

    df = get_orders_data()

    return {
        "totalRevenue":
            round(df["NetRevenue"].sum(), 2),

        "totalProfit":
            round(df["ProfitAmount"].sum(), 2),

        "totalOrders":
            len(df),

        "averageOrderValue":
            round(df["OrderValue"].mean(), 2)
    }

@router.get("/orders/channel-summary")
def channel_summary():

    df = get_orders_data()

    return (
        df.groupby("SalesChannel")["NetRevenue"]
        .sum()
        .round(2)
        .to_dict()
    )

@router.get("/orders/region-revenue")
def region_revenue():

    df = get_orders_data()

    return (
        df.groupby("WarehouseRegion")["NetRevenue"]
        .sum()
        .round(2)
        .to_dict()
    )

@router.get("/orders/status-summary")
def status_summary():

    df = get_orders_data()

    return (
        df["OrderStatus"]
        .value_counts()
        .to_dict()
    )

@router.get("/orders/revenue-by-month")
def revenue_by_month():

    df = get_orders_data()

    revenue = (
        df.groupby(
            ["OrderYear", "OrderMonth"]
        )["NetRevenue"]
        .sum()
        .reset_index()
    )

    revenue["Period"] = (
        revenue["OrderYear"].astype(str)
        + "-"
        + revenue["OrderMonth"].astype(str).str.zfill(2)
    )

    return (
        revenue[
            ["Period", "NetRevenue"]
        ]
        .to_dict(
            orient="records"
        )
    )


@router.get("/orders/revenue-comparison")
def revenue_comparison(period1: str, period2: str):

    df = get_orders_data()

    revenue = (
        df.groupby(
            ["OrderYear", "OrderMonth"]
        )["NetRevenue"]
        .sum()
        .reset_index()
    )

    revenue["Period"] = (
        revenue["OrderYear"].astype(str)
        + "-"
        + revenue["OrderMonth"].astype(str).str.zfill(2)
    )

    revenue_dict = dict(
        zip(
            revenue["Period"],
            revenue["NetRevenue"]
        )
    )

    if period1 not in revenue_dict:
        return {
            "error":
            f"No data found for {period1}"
        }

    if period2 not in revenue_dict:
        return {
            "error":
            f"No data found for {period2}"
        }

    revenue1 = revenue_dict[period1]
    revenue2 = revenue_dict[period2]

    difference = revenue2 - revenue1

    percentage_change = round(
        (
            difference / revenue1
        ) * 100,
        2
    )

    return {
        "period1": period1,
        "revenue1": round(revenue1, 2),

        "period2": period2,
        "revenue2": round(revenue2, 2),

        "difference": round(difference, 2),

        "percentage_change":
            percentage_change
    }

@router.get("/orders/latest-date")
def latest_date():

    df = get_orders_data()

    return {
        "latest_date":
            str(df["OrderDate"].max())
    }

@router.get("/orders/latest-business-day")
def latest_business_day():

    df = get_orders_data()

    latest_date = max(
        pd.to_datetime(
            df["OrderDate"],
            format="%d/%m/%y"
        )
    )

    return {
        "latest_date":
            latest_date.strftime(
                "%d/%m/%Y"
            )
    }