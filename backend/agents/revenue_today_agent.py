from backend.data_loader import (
    get_orders_data,
    get_product_data
)

import pandas as pd


def revenue_today_analysis():

    orders_df = get_orders_data()
    products_df = get_product_data()

    orders_df["OrderDate"] = pd.to_datetime(
        orders_df["OrderDate"],
        format="%d/%m/%y"
    )

    latest_date = orders_df["OrderDate"].max()

    yesterday = latest_date - pd.Timedelta(days=1)

    today_orders = orders_df[
        orders_df["OrderDate"] == latest_date
    ]

    yesterday_orders = orders_df[
        orders_df["OrderDate"] == yesterday
    ]

    today_revenue = round(
        today_orders["NetRevenue"].sum(),
        2
    )

    yesterday_revenue = round(
        yesterday_orders["NetRevenue"].sum(),
        2
    )

    profit_loss = round(
        today_revenue
        - yesterday_revenue,
        2
    )

    revenue_change = 0

    if yesterday_revenue > 0:

        revenue_change = round(
            (
                (
                    today_revenue -
                    yesterday_revenue
                )
                / yesterday_revenue
            ) * 100,
            2
        )

    # ===================================
    # JOIN PRODUCTS
    # ===================================

    today_sales = today_orders.merge(
        products_df[
            [
                "ProductID",
                "ProductName",
                "Category",
                "DemandScore",
                "InventoryLevel"
            ]
        ],
        on="ProductID",
        how="left"
    )

    # ===================================
    # TOP PRODUCTS
    # ===================================

    top_products = (
        today_sales
        .groupby(
            ["ProductName", "Category"]
        )["NetRevenue"]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(5)
        .reset_index()
    )

    top_product_list = (
        top_products.to_dict(
            orient="records"
        )
    )

    # ===================================
    # LOW PRODUCTS
    # ===================================

    low_products = (
        today_sales
        .groupby(
            ["ProductName", "Category"]
        )["NetRevenue"]
        .sum()
        .sort_values(
            ascending=True
        )
        .head(5)
        .reset_index()
    )

    low_product_list = (
        low_products.to_dict(
            orient="records"
        )
    )

    # ===================================
    # TOP CATEGORIES
    # ===================================

    category_sales = (
        today_sales
        .groupby("Category")
        ["NetRevenue"]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(5)
        .reset_index()
    )

    top_categories = (
        category_sales.to_dict(
            orient="records"
        )
    )

    # ===================================
    # TOMORROW FORECAST
    # ===================================

    confidence_score = 92

    forecast_multiplier = (
        confidence_score / 100
    )

    tomorrow_revenue = round(
        today_revenue *
        (
            1 +
            (revenue_change / 100)
            * forecast_multiplier
        ),
        2
    )

    revenue_opportunity = round(
        tomorrow_revenue -
        today_revenue,
        2
    )

    # ===================================
    # RECOMMENDATIONS
    # ===================================

    recommendations = [

        "Increase advertising budget for top-performing products.",

        "Ensure inventory availability for best-selling categories.",

        "Review underperforming products for pricing or promotion opportunities."
    ]

    return {

        "report_type":
            "daily_sales",

        "confidence_score":
            "0.92",

        "executive_summary":
        (
            f"Revenue today was "
            f"${today_revenue:,.2f} "
            f"compared to "
            f"${yesterday_revenue:,.2f} yesterday. "
            f"Revenue changed by "
            f"{revenue_change}% "
            f"with a net difference of "
            f"${profit_loss:,.2f}."
        ),
        "today_revenue":
            today_revenue,

        "profit_loss":
            profit_loss,

        "yesterday_revenue":
            yesterday_revenue,

        "revenue_change":
            revenue_change,

        "tomorrow_forecast":
            tomorrow_revenue,

        "revenue_opportunity":
            revenue_opportunity,

        "top_products":
            top_product_list,

        "low_products":
            low_product_list,

        "top_categories":
            top_categories,


        "key_findings": [

            f"Today's revenue: ${today_revenue:,.2f}",

            f"Yesterday's revenue: ${yesterday_revenue:,.2f}",

            f"Revenue difference: ${profit_loss:,.2f}",

            f"Revenue change: {revenue_change}%",

            f"Forecast revenue tomorrow: ${tomorrow_forecast:,.2f}"
        ]

        "business_risks": [

            "Daily revenue fluctuations may impact monthly targets.",

            "Inventory shortages could affect top-selling products.",

            "Declining products may reduce profitability."
        ],

        "recommendations":
            recommendations
    }