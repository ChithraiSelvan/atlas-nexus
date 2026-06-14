from backend.data_loader import (
    get_orders_data,
    get_product_data
)

import pandas as pd

def build_sales_report(
    current_df,
    previous_df,
    products_df,
    report_type,
    current_label,
    previous_label,
    forecast_multiplier
):

    current_revenue = round(
        current_df["NetRevenue"].sum(),
        2
    )

    previous_revenue = round(
        previous_df["NetRevenue"].sum(),
        2
    )

    # =====================================================
    # GROWTH %
    # =====================================================

    growth = 0

    if previous_revenue > 0:

        growth = round(
            (
                (
                    current_revenue
                    - previous_revenue
                )
                /
                previous_revenue
            ) * 100,
            2
        )

    # =====================================================
    # PROFIT / LOSS
    # =====================================================

    profit_loss = round(
        current_revenue
        - previous_revenue,
        2
    )

    # =====================================================
    # PRODUCT PERFORMANCE
    # =====================================================

    product_sales = (
        current_df
        .groupby("ProductID")["NetRevenue"]
        .sum()
        .reset_index()
    )

    product_sales = product_sales.merge(
        products_df[
            [
                "ProductID",
                "ProductName",
                "Category"
            ]
        ],
        on="ProductID",
        how="left"
    )

    top_products = (
        product_sales
        .sort_values(
            "NetRevenue",
            ascending=False
        )
        .head(5)
        [
            [
                "ProductName",
                "Category",
                "NetRevenue"
            ]
        ]
        .to_dict(
            orient="records"
        )
    )

    low_products = (
        product_sales
        .sort_values(
            "NetRevenue",
            ascending=True
        )
        .head(5)
        [
            [
                "ProductName",
                "Category",
                "NetRevenue"
            ]
        ]
        .to_dict(
            orient="records"
        )
    )

    # =====================================================
    # CATEGORY PERFORMANCE
    # =====================================================

    top_categories = (

        product_sales
        .groupby("Category")
        ["NetRevenue"]
        .sum()
        .reset_index()
        .sort_values(
            "NetRevenue",
            ascending=False
        )
        .head(5)
        .to_dict(
            orient="records"
        )
    )

    # =====================================================
    # FORECAST
    # =====================================================

    forecast = round(
        current_revenue
        * forecast_multiplier,
        2
    )

    revenue_opportunity = round(
        forecast
        - current_revenue,
        2
    )

    # =====================================================
    # TOP CATEGORY
    # =====================================================

    top_category = None

    if len(top_categories) > 0:

        top_category = top_categories[0]["Category"]

    # =====================================================
    # RETURN
    # =====================================================

    return {

        # -------------------------------------------------
        # CORE
        # -------------------------------------------------

        "report_type":
            report_type,

        "confidence_score":
            "0.95",

        "executive_summary":
            (
                f"{current_label} revenue was "
                f"${current_revenue:,.2f} "
                f"compared to "
                f"${previous_revenue:,.2f} "
                f"during {previous_label}. "
                f"Revenue changed by "
                f"{growth}% "
                f"with a net difference of "
                f"${profit_loss:,.2f}."
            ),

        # -------------------------------------------------
        # GENERIC VALUES
        # -------------------------------------------------

        "current_revenue":
            current_revenue,

        "previous_revenue":
            previous_revenue,

        "profit_loss":
            profit_loss,

        "growth":
            growth,

        "forecast":
            forecast,

        "revenue_opportunity":
            revenue_opportunity,

        # -------------------------------------------------
        # UI COMPATIBILITY
        # IMPORTANT
        # -------------------------------------------------

        "weekly_revenue":
            current_revenue,

        "monthly_revenue":
            current_revenue,

        "quarterly_revenue":
            current_revenue,

        "yearly_revenue":
            current_revenue,

        "last_week_revenue":
            previous_revenue,

        "last_month_revenue":
            previous_revenue,

        "last_quarter_revenue":
            previous_revenue,

        "last_year_revenue":
            previous_revenue,

        "forecast_next_week":
            forecast,

        "forecast_next_month":
            forecast,

        "forecast_next_quarter":
            forecast,

        "forecast_next_year":
            forecast,

        # -------------------------------------------------
        # LABELS
        # -------------------------------------------------

        "current_period":
            current_label,

        "previous_period":
            previous_label,

        # -------------------------------------------------
        # PRODUCTS
        # -------------------------------------------------

        "top_products":
            top_products,

        "low_products":
            low_products,

        "top_categories":
            top_categories,

        "top_category":
            top_category,

        # -------------------------------------------------
        # FINDINGS
        # -------------------------------------------------

        "key_findings": [

            f"{current_label} revenue: ${current_revenue:,.2f}",

            f"{previous_label} revenue: ${previous_revenue:,.2f}",

            f"Revenue difference: ${profit_loss:,.2f}",

            f"Growth rate: {growth}%",

            f"Forecast revenue: ${forecast:,.2f}",

            f"Revenue opportunity: ${revenue_opportunity:,.2f}"
        ],

        # -------------------------------------------------
        # RISKS
        # -------------------------------------------------

        "business_risks": [

            "Revenue concentration risk.",

            "Inventory availability risk.",

            "Category performance imbalance."
        ],

        # -------------------------------------------------
        # RECOMMENDATIONS
        # -------------------------------------------------

        "recommendations": [

            "Invest more in winning categories.",

            "Maintain inventory for top products.",

            "Review low-performing products."
        ]
    }
def prepare_orders():

    orders_df = get_orders_data()

    orders_df["OrderDate"] = pd.to_datetime(
        orders_df["OrderDate"],
        format="%d/%m/%y"
    )

    return orders_df


def revenue_today_analysis():

    orders_df = prepare_orders()
    products_df = get_product_data()

    latest_date = orders_df["OrderDate"].max()

    yesterday = latest_date - pd.Timedelta(days=1)

    today_df = orders_df[
        orders_df["OrderDate"] == latest_date
    ]

    yesterday_df = orders_df[
        orders_df["OrderDate"] == yesterday
    ]

    today_revenue = round(
        today_df["NetRevenue"].sum(),
        2
    )

    yesterday_revenue = round(
        yesterday_df["NetRevenue"].sum(),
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
                    today_revenue
                    - yesterday_revenue
                )
                /
                yesterday_revenue
            )
            * 100,
            2
        )

    # PRODUCT PERFORMANCE

    product_sales = (
        today_df
        .groupby("ProductID")
        ["NetRevenue"]
        .sum()
        .reset_index()
    )

    product_sales = product_sales.merge(

        products_df[
            [
                "ProductID",
                "ProductName",
                "Category"
            ]
        ],

        on="ProductID",
        how="left"
    )

    top_products = (
        product_sales
        .sort_values(
            "NetRevenue",
            ascending=False
        )
        .head(5)
        [
            [
                "ProductName",
                "Category",
                "NetRevenue"
            ]
        ]
        .to_dict(
            orient="records"
        )
    )

    low_products = (
        product_sales
        .sort_values(
            "NetRevenue",
            ascending=True
        )
        .head(5)
        [
            [
                "ProductName",
                "Category",
                "NetRevenue"
            ]
        ]
        .to_dict(
            orient="records"
        )
    )

    # CATEGORY PERFORMANCE

    category_sales = (
        product_sales
        .groupby("Category")
        ["NetRevenue"]
        .sum()
        .reset_index()
        .sort_values(
            "NetRevenue",
            ascending=False
        )
        .head(5)
    )

    top_categories = (
        category_sales
        .to_dict(
            orient="records"
        )
    )

    # FORECAST

    tomorrow_forecast = round(
        today_revenue * 1.0044,
        2
    )

    revenue_opportunity = round(
        tomorrow_forecast
        - today_revenue,
        2
    )

    # BUSINESS RISKS

    business_risks = [

        "Daily revenue fluctuations may impact monthly targets.",

        "Inventory shortages could affect top-selling products.",

        "Declining products may reduce profitability."
    ]

    # RECOMMENDATIONS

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

        "yesterday_revenue":
            yesterday_revenue,

        "profit_loss":
            profit_loss,

        "revenue_change":
            revenue_change,

        "tomorrow_forecast":
            tomorrow_forecast,

        "revenue_opportunity":
            revenue_opportunity,

        "top_products":
            top_products,

        "low_products":
            low_products,

        "top_categories":
            top_categories,


        "key_findings": [

            f"Today's revenue: ${today_revenue:,.2f}",

            f"Yesterday's revenue: ${yesterday_revenue:,.2f}",

            f"Profit/Loss: ${profit_loss:,.2f}",

            f"Revenue change: {revenue_change}%",

            f"Forecast revenue tomorrow: ${tomorrow_forecast:,.2f}"
        ],

        "business_risks":
            business_risks,

        "recommendations":
            recommendations
    }

def weekly_sales_analysis():

    orders_df = prepare_orders()
    products_df = get_product_data()

    latest_date = orders_df["OrderDate"].max()

    current_start = (
        latest_date
        - pd.Timedelta(days=6)
    )

    previous_end = (
        current_start
        - pd.Timedelta(days=1)
    )

    previous_start = (
        previous_end
        - pd.Timedelta(days=6)
    )

    current_df = orders_df[
        (
            orders_df["OrderDate"]
            >= current_start
        )
        &
        (
            orders_df["OrderDate"]
            <= latest_date
        )
    ]

    previous_df = orders_df[
        (
            orders_df["OrderDate"]
            >= previous_start
        )
        &
        (
            orders_df["OrderDate"]
            <= previous_end
        )
    ]

    report = build_sales_report(
        current_df=current_df,
        previous_df=previous_df,
        products_df=products_df,
        report_type="weekly_sales",
        current_label="Current Week",
        previous_label="Previous Week",
        forecast_multiplier=1.03
    )

    report["current_period"] = (
        f"{current_start.strftime('%d-%m-%Y')} "
        f"to "
        f"{latest_date.strftime('%d-%m-%Y')}"
    )

    report["previous_period"] = (
        f"{previous_start.strftime('%d-%m-%Y')} "
        f"to "
        f"{previous_end.strftime('%d-%m-%Y')}"
    )

    report["executive_summary"] = (
        f"Revenue from "
        f"{current_start.strftime('%d-%m-%Y')} "
        f"to "
        f"{latest_date.strftime('%d-%m-%Y')} "
        f"was ${report['current_revenue']:,.2f}, "
        f"compared to "
        f"${report['previous_revenue']:,.2f} "
        f"during the previous 7-day period."
    )

    report["key_findings"].append(
        f"Current period: {report['current_period']}"
    )

    report["key_findings"].append(
        f"Previous period: {report['previous_period']}"
    )

    return report


def monthly_sales_analysis():

    orders_df = prepare_orders()
    products_df = get_product_data()

    latest_year = orders_df["OrderYear"].max()

    latest_month = (
        orders_df[
            orders_df["OrderYear"]
            == latest_year
        ]["OrderMonth"].max()
    )

    current_df = orders_df[
        (orders_df["OrderYear"] == latest_year)
        &
        (orders_df["OrderMonth"] == latest_month)
    ]

    previous_df = orders_df[
        (orders_df["OrderYear"] == latest_year)
        &
        (orders_df["OrderMonth"] == latest_month - 1)
    ]

    return build_sales_report(
        current_df,
        previous_df,
        products_df,
        "monthly_sales",
        "Monthly",
        "Last Month",
        1.05
    )


def quarterly_sales_analysis():

    orders_df = prepare_orders()
    products_df = get_product_data()

    latest_year = orders_df["OrderYear"].max()

    latest_quarter = (
        orders_df[
            orders_df["OrderYear"]
            == latest_year
        ]["OrderQuarter"].max()
    )

    current_df = orders_df[
        (orders_df["OrderYear"] == latest_year)
        &
        (orders_df["OrderQuarter"] == latest_quarter)
    ]

    previous_q = (
        f"Q{int(latest_quarter[1]) - 1}"
    )

    previous_df = orders_df[
        (orders_df["OrderYear"] == latest_year)
        &
        (orders_df["OrderQuarter"] == previous_q)
    ]

    return build_sales_report(
        current_df,
        previous_df,
        products_df,
        "quarterly_sales",
        latest_quarter,
        previous_q,
        1.08
    )


def yearly_sales_analysis():

    orders_df = prepare_orders()
    products_df = get_product_data()

    latest_year = (
        orders_df["OrderYear"].max()
    )

    current_df = orders_df[
        orders_df["OrderYear"]
        == latest_year
    ]

    previous_df = orders_df[
        orders_df["OrderYear"]
        == latest_year - 1
    ]

    return build_sales_report(
        current_df,
        previous_df,
        products_df,
        "yearly_sales",
        str(latest_year),
        str(latest_year - 1),
        1.12
    )