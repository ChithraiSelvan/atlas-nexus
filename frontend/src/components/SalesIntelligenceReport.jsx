function SalesIntelligenceReport({ data }) {

  if (!data) return null;

  const reportType =
    data.report_type || "daily_sales";

  const topCategory =
    data.top_categories?.[0];

  const reportConfig = {

    daily_sales: {
      title: "Daily Revenue Intelligence",
      revenue:
        data.today_revenue,
      growth:
        data.revenue_change,
      forecastLabel:
        "Tomorrow Forecast",
      forecast:
        data.tomorrow_forecast
    },

    weekly_sales: {
      title: "Weekly Revenue Intelligence",
      revenue:
        data.weekly_revenue,
      growth:
        data.growth,
      forecastLabel:
        "Next Week Forecast",
      forecast:
        data.forecast_next_week
    },

    monthly_sales: {
      title: "Monthly Revenue Intelligence",
      revenue:
        data.monthly_revenue,
      growth:
        data.growth,
      forecastLabel:
        "Next Month Forecast",
      forecast:
        data.forecast_next_month
    },

    quarterly_sales: {
      title: "Quarterly Revenue Intelligence",
      revenue:
        data.quarterly_revenue,
      growth:
        data.growth,
      forecastLabel:
        "Next Quarter Forecast",
      forecast:
        data.forecast_next_quarter
    },

    yearly_sales: {
      title: "Yearly Revenue Intelligence",
      revenue:
        data.yearly_revenue,
      growth:
        data.growth,
      forecastLabel:
        "Next Year Forecast",
      forecast:
        data.forecast_next_year
    }
  };

  const config =
    reportConfig[reportType];

  return (

    <>

      {/* CEO BRIEFING */}

      <div
        style={{
          background:
            "linear-gradient(135deg,#0F172A,#1E293B)",
          color: "#FFFFFF",
          borderRadius: "24px",
          padding: "30px",
          marginBottom: "20px",
          boxShadow:
            "0 12px 40px rgba(15,23,42,0.25)"
        }}
      >

        <div
          style={{
            fontSize: "14px",
            opacity: 0.8,
            marginBottom: "10px"
          }}
        >
          ATLAS CEO BRIEFING
        </div>

        <h2
          style={{
            margin: 0,
            marginBottom: "15px"
          }}
        >
          {config.title}
        </h2>

        <div
          style={{
            fontSize: "18px",
            lineHeight: "1.8"
          }}
        >

          Revenue changed by
          <strong> {data.growth}% </strong>

            with a net revenue difference of

         <strong>
            {" "}
            ${Number(
            data.profit_loss || 0
            ).toLocaleString()}
         </strong>
          

          during the selected period.

          Atlas AI identified

          <strong>
            {" "}
            {topCategory?.Category}
          </strong>

          as the strongest revenue driver.

          Estimated revenue opportunity:

          <strong>
            {" "}
            +$
            {Number(
              data.revenue_opportunity || 0
            ).toLocaleString()}
          </strong>
        </div>

      </div>

      {/* KPI ROW */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(5,1fr)",
          gap: "20px",
          marginBottom: "20px"
        }}
      >

        <KpiCard
          title="Revenue"
          value={`$${Number(
            config.revenue || 0
          ).toLocaleString()}`}
          color="#2563EB"
        />

        <KpiCard
          title="Growth"
          value={`${config.growth || 0}%`}
          color="#16A34A"
        />

        <KpiCard
          title={config.forecastLabel}
          value={`$${Number(
            config.forecast || 0
          ).toLocaleString()}`}
          color="#7C3AED"
        />

        <KpiCard
          title="Revenue Opportunity"
          value={`+$${Number(
            data.revenue_opportunity || 0
          ).toLocaleString()}`}
          color="#EA580C"
        />

        <KpiCard
        title="Profit / Loss"
        value={`$${Number(
            data.profit_loss || 0
        ).toLocaleString()}`}
        color={
            Number(data.profit_loss || 0) >= 0
            ? "#16A34A"
            : "#DC2626"
        }
        />

      </div>

      {/* REVENUE DRIVERS */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "2fr 1fr",
          gap: "20px",
          marginBottom: "20px"
        }}
      >

        <div
          style={{
            background: "#FFFFFF",
            borderRadius: "24px",
            padding: "28px",
            border: "1px solid #E2E8F0"
          }}
        >

          <h3>
            Revenue Drivers
          </h3>

          {data.top_categories?.map(
            (item, index) => (

              <div
                key={index}
                style={{
                  display: "flex",
                  justifyContent:
                    "space-between",
                  padding: "12px 0"
                }}
              >

                <strong>
                  {item.Category}
                </strong>

                <span>
                  $
                  {Number(
                    item.NetRevenue
                  ).toLocaleString()}
                </span>

              </div>

            )
          )}

        </div>

        <div
          style={{
            background:
              "linear-gradient(135deg,#2563EB,#1D4ED8)",
            color: "#FFFFFF",
            borderRadius: "24px",
            padding: "28px"
          }}
        >

          <div>
            BIGGEST OPPORTUNITY
          </div>

          <h3>
            {topCategory?.Category}
          </h3>

          <div
            style={{
              fontSize: "42px",
              fontWeight: "700",
              marginTop: "20px"
            }}
          >
            +$
            {Number(
              data.revenue_opportunity || 0
            ).toLocaleString()}
          </div>

        </div>

      </div>

      {/* TOP PRODUCTS */}

      <div
        style={{
          background: "#FFFFFF",
          borderRadius: "24px",
          padding: "28px",
          marginBottom: "20px",
          border: "1px solid #E2E8F0"
        }}
      >

        <h3>
          Top Performing Products
        </h3>

        {data.top_products?.map(
          (item, index) => (

            <div
              key={index}
              style={{
                display: "flex",
                justifyContent:
                  "space-between",
                padding: "14px 0",
                borderBottom:
                  "1px solid #E2E8F0"
              }}
            >

              <div>

                <strong>
                  {item.ProductName}
                </strong>

                <div>
                  {item.Category}
                </div>

              </div>

              <div
                style={{
                  color: "#16A34A",
                  fontWeight: "700"
                }}
              >
                $
                {Number(
                  item.NetRevenue
                ).toLocaleString()}
              </div>

            </div>

          )
        )}

      </div>

      {/* LOW PRODUCTS */}

      <div
        style={{
          background: "#FEF2F2",
          borderRadius: "24px",
          padding: "28px",
          marginBottom: "20px",
          border: "1px solid #FECACA"
        }}
      >

        <h3
          style={{
            color: "#DC2626"
          }}
        >
          Revenue Leakage
        </h3>

        {data.low_products?.map(
          (item, index) => (

            <div
              key={index}
              style={{
                display: "flex",
                justifyContent:
                  "space-between",
                padding: "12px 0"
              }}
            >

              <div>

                <strong>
                  {item.ProductName}
                </strong>

                <div>
                  Low demand product
                </div>

              </div>

              <div
                style={{
                  color: "#DC2626",
                  fontWeight: "700"
                }}
              >
                $
                {Number(
                  item.NetRevenue
                ).toLocaleString()}
              </div>

            </div>

          )
        )}

      </div>

      {/* CEO PRIORITIES */}

      <div
        style={{
          background: "#FFFFFF",
          borderRadius: "24px",
          padding: "28px",
          border: "1px solid #E2E8F0",
          marginBottom: "20px"
        }}
      >

        <h3>
          CEO Priorities
        </h3>

        {data.recommendations?.map(
          (item, index) => (

            <div
              key={index}
              style={{
                padding: "16px",
                background:
                  "#F8FAFC",
                borderRadius: "12px",
                marginBottom: "12px"
              }}
            >

              <strong>
                Priority {index + 1}
              </strong>

              <div
                style={{
                  marginTop: "6px"
                }}
              >
                {item}
              </div>

            </div>

          )
        )}

      </div>

    </>

  );
}

function KpiCard({
  title,
  value,
  color
}) {

  return (

    <div
      style={{
        background: "#FFFFFF",
        borderRadius: "20px",
        padding: "24px",
        border: "1px solid #E2E8F0",
        boxShadow:
          "0 12px 40px rgba(15,23,42,0.08)"
      }}
    >

      <div
        style={{
          color: "#64748B",
          marginBottom: "12px"
        }}
      >
        {title}
      </div>

      <div
        style={{
          fontSize: "32px",
          fontWeight: "700",
          color
        }}
      >
        {value}
      </div>

    </div>

  );
}

export default SalesIntelligenceReport;