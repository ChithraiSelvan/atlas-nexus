from fastapi import FastAPI
from backend.routes.employee_routes import router as employee_router
from backend.routes.product_routes import router as product_router
from backend.routes.dashboard_routes import router as dashboard_router
from backend.routes.orders_routes import router as orders_router
from backend.routes.customer_routes import router as customer_router
from backend.routes.agent_routes import (router as agent_router)
from backend.routes.support_routes import router as support_router
from backend.routes.reviews_routes import (router as reviews_router)
from backend.routes.supplier_routes import (router as supplier_router)
from backend.routes.projects_routes import (router as projects_router)
from backend.routes.meetings_routes import (router as meetings_router)
from backend.routes.emails_routes import (router as emails_router)
from backend.routes.documents_routes import (router as documents_router)
from backend.routes.knowledge_routes import (router as knowledge_router)
from backend.routes.knowledge_search_routes import (router as knowledge_search_router)
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.dashboard_summary_routes import (
    router as dashboard_summary_router
)

app = FastAPI(
    title="Atlas Nexus API",
    description="AI Chief of Staff for Enterprise Decision Intelligence",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employee_router)
app.include_router(dashboard_router)
app.include_router(product_router)
app.include_router(orders_router)
app.include_router(customer_router)
app.include_router(agent_router)
app.include_router(support_router)
app.include_router(reviews_router)
app.include_router(supplier_router)
app.include_router(projects_router)
app.include_router(meetings_router)
app.include_router(emails_router)
app.include_router(documents_router)
app.include_router(knowledge_router)
app.include_router(knowledge_search_router)
app.include_router(dashboard_summary_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Atlas Nexus",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }