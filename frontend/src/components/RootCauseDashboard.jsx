function RootCauseDashboard({ data }) {

  if (!data) return null;

  return (

    <>

      {/* KPI ROW */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(4,1fr)",
          gap: "20px",
          marginBottom: "20px"
        }}
      >

        <KpiCard
          title="Revenue Difference"
          value={`$${Number(
            data.profit_loss
          ).toLocaleString()}`}
          color={
            data.profit_loss >= 0
              ? "#16A34A"
              : "#DC2626"
          }
        />

        <KpiCard
          title="Growth"
          value={`${data.growth}%`}
          color="#2563EB"
        />

        <KpiCard
          title="Current Revenue"
          value={`$${Number(
            data.current_revenue
          ).toLocaleString()}`}
          color="#7C3AED"
        />

        <KpiCard
          title="Previous Revenue"
          value={`$${Number(
            data.previous_revenue
          ).toLocaleString()}`}
          color="#EA580C"
        />

      </div>

      {/* ROOT CAUSE SUMMARY */}

      <div
        style={{
          background:
            "#EFF6FF",
          padding: "24px",
          borderRadius: "20px",
          marginBottom: "20px"
        }}
      >

        <h3>
          Atlas Root Cause Summary
        </h3>

        {
          data.root_cause_summary?.map(
            (item,index) => (
              <p key={index}>
                • {item}
              </p>
            )
          )
        }

      </div>

      {/* DRIVERS + LEAKAGE */}

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "1fr 1fr",
          gap: "20px",
          marginBottom: "20px"
        }}
      >

        {/* POSITIVE */}

        <div
          style={{
            background:"#F0FDF4",
            padding:"24px",
            borderRadius:"20px"
          }}
        >

          <h3>
            Revenue Drivers
          </h3>

          {
            data.top_positive_drivers?.map(
              (item,index) => (

                <div
                  key={index}
                  style={{
                    padding:"10px 0"
                  }}
                >

                  <strong>
                    {item.ProductName}
                  </strong>

                  <div>
                    +$
                    {Number(
                      item.RevenueImpact
                    ).toLocaleString()}
                  </div>

                </div>

              )
            )
          }

        </div>

        {/* NEGATIVE */}

        <div
          style={{
            background:"#FEF2F2",
            padding:"24px",
            borderRadius:"20px"
          }}
        >

          <h3>
            Revenue Leakage
          </h3>

          {
            data.top_negative_drivers?.map(
              (item,index) => (

                <div
                  key={index}
                  style={{
                    padding:"10px 0"
                  }}
                >

                  <strong>
                    {item.ProductName}
                  </strong>

                  <div>
                    $
                    {Number(
                      item.RevenueImpact
                    ).toLocaleString()}
                  </div>

                </div>

              )
            )
          }

        </div>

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
        background:"#FFFFFF",
        padding:"24px",
        borderRadius:"20px",
        border:"1px solid #E2E8F0"
      }}
    >

      <div>
        {title}
      </div>

      <div
        style={{
          fontSize:"32px",
          fontWeight:"700",
          color
        }}
      >
        {value}
      </div>

    </div>

  );
}

export default RootCauseDashboard;