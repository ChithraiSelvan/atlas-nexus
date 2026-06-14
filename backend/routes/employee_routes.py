from fastapi import APIRouter
from backend.data_loader import get_employee_data

router = APIRouter()

@router.get("/employees/count")
def employee_count():
    df = get_employee_data()

    return {
        "total_employees": len(df)
    }

    return count


@router.get("/employees/sample")
def employee_sample():

    df = get_employee_data()

    sample = (
        df.head(10)
        .fillna("")
        .astype(str)
        .to_dict(orient="records")
    )

    return sample

@router.get("/employees/department-summary")
def department_summary():

    df = get_employee_data()

    summary = (
        df["Department"]
        .value_counts()
        .to_dict()
    )

    return summary


@router.get("/employees/region-summary")
def region_summary():

    df = get_employee_data()

    summary = (
        df["Region"]
        .value_counts()
        .to_dict()
    )

    return summary


@router.get("/employees/attrition-summary")
def attrition_summary():

    df = get_employee_data()

    summary = (
        df["AttritionRisk"]
        .value_counts()
        .to_dict()
    )

    return summary