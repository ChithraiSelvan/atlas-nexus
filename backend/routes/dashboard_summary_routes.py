from fastapi import APIRouter

from backend.data_loader import (
    get_orders_data,
    get_customer_data,
    get_employee_data,
    get_projects_data
)

router = APIRouter(tags=["Dashboard"])

@router.get("/dashboard/summary")
def dashboard_summary():

    orders_df = get_orders_data()
    customers_df = get_customer_data()
    employees_df = get_employee_data()
    projects_df = get_projects_data()

    revenue = round(
        orders_df["NetRevenue"].sum() / 1000000,
        0
    )

    customers = len(customers_df)

    employees = len(employees_df)

    projects = len(projects_df)

    return {
        "revenue": revenue,
        "customers": customers,
        "employees": employees,
        "projects": projects
    }