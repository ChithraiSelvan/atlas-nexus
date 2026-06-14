import pandas as pd
from pathlib import Path

# Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset Directory
DATASET_DIR = BASE_DIR / "datasets"


# =========================
# Employees
# =========================

employee_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusEmployee.csv"
)

def get_employee_data():
    return employee_df


# =========================
# Products
# =========================

product_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusProduct.csv"
)

def get_product_data():
    return product_df


# =========================
# Orders
# =========================

orders_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusOrders.csv"
)

def get_orders_data():
    return orders_df


# =========================
# Customers
# =========================

customer_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusCustomer.csv"
)

def get_customer_data():
    return customer_df


# =========================
# Support Tickets
# =========================

support_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusSupportTickets.csv"
)

def get_support_data():
    return support_df


# =========================
# Reviews
# =========================

reviews_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusReviews.csv"
)

def get_reviews_data():
    return reviews_df


# =========================
# Suppliers
# =========================

supplier_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusSupplier.csv"
)

def get_supplier_data():
    return supplier_df


# =========================
# Projects
# =========================

projects_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusProjects.csv"
)

def get_projects_data():
    return projects_df


# =========================
# Meetings
# =========================

meetings_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusMeetings.csv"
)

def get_meetings_data():
    return meetings_df


# =========================
# Emails
# =========================

emails_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusEmails.csv"
)

def get_emails_data():
    return emails_df


# =========================
# Documents
# =========================

documents_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusDocuments.csv"
)

def get_documents_data():
    return documents_df


# =========================
# Knowledge Base
# =========================

knowledge_df = pd.read_csv(
    DATASET_DIR / "AtlasNexusKnowledgeBase.csv"
)

def get_knowledge_data():
    return knowledge_df



# Compatibility aliases

def get_products_data():
    return get_product_data()

def get_order_data():
    return get_orders_data()

def get_suppliers_data():
    return get_supplier_data()

def get_project_data():
    return get_projects_data()

def get_document_data():
    return get_documents_data()

def get_email_data():
    return get_emails_data()

def get_meeting_data():
    return get_meetings_data()