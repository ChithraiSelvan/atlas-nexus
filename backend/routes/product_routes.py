from fastapi import APIRouter
from backend.data_loader import get_product_data

router = APIRouter()

@router.get("/products/count")
def product_count():

    df = get_product_data()

    return {
        "total_products": len(df)
    }


@router.get("/products/sample")
def product_sample():

    df = get_product_data()

    return (
        df.head(10)
        .fillna("")
        .astype(str)
        .to_dict(orient="records")
    )


@router.get("/products/category-summary")
def category_summary():

    df = get_product_data()

    return (
        df["Category"]
        .value_counts()
        .to_dict()
    )


@router.get("/products/brand-summary")
def brand_summary():

    df = get_product_data()

    return (
        df["Brand"]
        .value_counts()
        .to_dict()
    )


@router.get("/products/inventory-summary")
def inventory_summary():

    df = get_product_data()

    inventory = {
        "Low Stock": len(df[df["InventoryLevel"] < 100]),
        "Medium Stock": len(df[(df["InventoryLevel"] >= 100) & (df["InventoryLevel"] < 500)]),
        "High Stock": len(df[df["InventoryLevel"] >= 500])
    }

    return inventory


@router.get("/products/columns")
def product_columns():

    df = get_product_data()

    return {
        "columns": list(df.columns)
    }

@router.get("/products/inventory-risk")
def inventory_risk():

    df = get_product_data()

    return {
        "low_stock_products":
            int(
                (
                    df["InventoryLevel"]
                    < df["ReorderPoint"]
                ).sum()
            ),

        "average_inventory":
            round(
                df["InventoryLevel"].mean(),
                2
            ),

        "average_reorder_point":
            round(
                df["ReorderPoint"].mean(),
                2
            )
    }