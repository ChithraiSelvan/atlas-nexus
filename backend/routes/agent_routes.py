from fastapi import APIRouter
from backend.agents.executive_agent import (
    generate_executive_summary, 
    customer_risk_investigation, 
    revenue_investigation, 
    workforce_investigation,
    project_risk_investigation,
    executive_router,
    root_cause_analysis,
    knowledge_investigation
)


router = APIRouter()

@router.get("/agent/executive-summary")
def executive_summary():

    return generate_executive_summary()

@router.get("/agent/customer-risk-investigation")
def customer_risk_investigation():

    return investigate_customer_risk()

    from fastapi import APIRouter


@router.get(
    "/agent/revenue-investigation"
)
def revenue_analysis():

    return revenue_investigation()


@router.get(
    "/agent/workforce-investigation"
)
def workforce_analysis():

    return workforce_investigation()


@router.get("/agent/project-risk-investigation")
def project_risk():

    return project_risk_investigation()


@router.get("/agent/ask")
def ask_agent(question: str):

    return executive_router(question)


@router.get("/agent/root-cause-analysis")
def root_cause(period1: str, period2: str):

    return root_cause_analysis(
        period1,
        period2
    )


@router.get("/agent/knowledge-ask")
def knowledge_ask(question: str):

    return knowledge_investigation(
        question
    )

