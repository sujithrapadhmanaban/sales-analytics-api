import pandas as pd
from db import supabase


def fetch_sales_data():
    data = supabase.table("sales").select("*").execute()
    return data.data


def validate_columns(df, required_cols):
    for col in required_cols:
        if col not in df.columns:
            return False, f"{col} column missing"
    return True, None


def get_total_revenue():
    sales = fetch_sales_data()

    if not sales:
        return {"total_revenue": 0}

    df = pd.DataFrame(sales)

    valid, error = validate_columns(df, ["amount", "quantity"])
    if not valid:
        return {"error": error}

    df["total_amount"] = df["amount"] * df["quantity"]

    total = df["total_amount"].sum()

    return {"total_revenue": float(total)}


def get_top_product():
    sales = fetch_sales_data()

    if not sales:
        return {"message": "No data available"}

    df = pd.DataFrame(sales)

    valid, error = validate_columns(df, ["product_name", "quantity"])
    if not valid:
        return {"error": error}

    grouped = df.groupby("product_name")["quantity"].sum()

    top_product = grouped.idxmax()
    top_quantity = grouped.max()

    return {
        "top_product": top_product,
        "total_quantity": int(top_quantity)
    }


def get_category_sales():
    sales = fetch_sales_data()

    if not sales:
        return {"message": "No data available"}

    df = pd.DataFrame(sales)

    valid, error = validate_columns(df, ["category", "amount", "quantity"])
    if not valid:
        return {"error": error}

    df["total_amount"] = df["amount"] * df["quantity"]

    grouped = df.groupby("category")["total_amount"].sum()

    return {str(k): int(v) for k, v in grouped.items()}


def get_daily_sales():
    sales = fetch_sales_data()

    if not sales:
        return {"message": "No data available"}

    df = pd.DataFrame(sales)

    valid, error = validate_columns(df, ["sale_date", "amount", "quantity"])
    if not valid:
        return {"error": error}

    df["total_amount"] = df["amount"] * df["quantity"]

    grouped = df.groupby("sale_date")["total_amount"].sum()

    return {str(k): int(v) for k, v in grouped.items()}


def get_top_products():
    sales = fetch_sales_data()

    if not sales:
        return {"message": "No data available"}

    df = pd.DataFrame(sales)

    valid, error = validate_columns(df, ["product_name", "quantity"])
    if not valid:
        return {"error": error}

    grouped = df.groupby("product_name")["quantity"].sum()

    sorted_products = grouped.sort_values(ascending=False)
    top_3 = sorted_products.head(3)

    result = []
    for product, qty in top_3.items():
        result.append({
            "product": product,
            "total": int(qty)
        })

    return {"top_products": result}