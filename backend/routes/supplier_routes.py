from fastapi import APIRouter
from backend.data_loader import get_supplier_data

router = APIRouter()

@router.get("/suppliers/count")
def supplier_count():

    df = get_supplier_data()

    return {
        "total_suppliers": len(df)
    }


@router.get("/suppliers/columns")
def supplier_columns():

    df = get_supplier_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/suppliers/supplier-health")
def supplier_health():

    df = get_supplier_data()

    return {
        "totalSuppliers": len(df),

        "averageLeadTime":
            round(
                df["AverageLeadTimeDays"].mean(),
                2
            ),

        "averageOnTimeDelivery":
            round(
                df["OnTimeDeliveryRate"].mean(),
                2
            ),

        "averageQualityScore":
            round(
                df["QualityScore"].mean(),
                2
            )
    }

@router.get("/suppliers/risk-summary")
def risk_summary():

    df = get_supplier_data()

    return {

        "averageSupplierRiskScore":
            round(
                df["SupplierRiskScore"].mean(),
                2
            ),

        "financialRisk":
            df["FinancialRisk"]
            .value_counts()
            .to_dict(),

        "operationalRisk":
            df["OperationalRisk"]
            .value_counts()
            .to_dict(),

        "complianceRisk":
            df["ComplianceRisk"]
            .value_counts()
            .to_dict()
    }

@router.get("/suppliers/strategic-summary")
def strategic_summary():

    df = get_supplier_data()

    return {
        "strategicSuppliers":
            len(
                df[
                    df["StrategicSupplier"] == "Yes"
                ]
            ),

        "preferredSuppliers":
            len(
                df[
                    df["PreferredSupplier"] == "Yes"
                ]
            )
    }

@router.get("/suppliers/region-summary")
def region_summary():

    df = get_supplier_data()

    return (
        df["Region"]
        .value_counts()
        .to_dict()
    )

@router.get("/suppliers/risk-sample")
def risk_sample():

    df = get_supplier_data()

    return {
        "FinancialRisk":
            df["FinancialRisk"]
            .value_counts()
            .to_dict(),

        "OperationalRisk":
            df["OperationalRisk"]
            .value_counts()
            .to_dict(),

        "ComplianceRisk":
            df["ComplianceRisk"]
            .value_counts()
            .to_dict()
    }