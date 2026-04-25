from fastapi import APIRouter
from db import supabase
from models import Sale
from services.analytics import (
    get_total_revenue,
    get_top_product,
    get_category_sales,
    get_daily_sales,
    get_top_products
)

router = APIRouter()


@router.post("/add-sale", summary="Add new sales record")
def add_sale(sale: Sale):
    data = supabase.table("sales").insert(sale.dict()).execute()
    return data


@router.get("/sales", summary="Get all sales records")
def get_sales():
    data = supabase.table("sales").select("*").execute()
    return data


@router.get("/total-revenue", summary="Get total revenue")
def total_revenue():
    return get_total_revenue()


@router.get("/top-product", summary="Get top selling product")
def top_product():
    return get_top_product()


@router.get("/category-sales", summary="Get category-wise sales")
def category_sales():
    return get_category_sales()


@router.get("/daily-sales", summary="Get daily sales data")
def daily_sales():
    return get_daily_sales()


@router.get("/top-products", summary="Get top 3 products")
def top_products():
    return get_top_products()