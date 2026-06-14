from fastapi import APIRouter

router = APIRouter(tags=["System"])

@router.get("/system/tools")
def list_tools():

    return {
        "tools": [

            {
                "name": "customer_risk_investigation",
                "description":
                "Analyze customer churn risk"
            },

            {
                "name": "revenue_investigation",
                "description":
                "Analyze revenue performance"
            },

            {
                "name": "workforce_investigation",
                "description":
                "Analyze workforce risks"
            },

            {
                "name": "project_risk_investigation",
                "description":
                "Analyze project portfolio risks"
            },

            {
                "name": "root_cause_analysis",
                "description":
                "Compare business periods"
            }
        ]
    }