from fastapi import FastAPI
from routes.sales import router as sales_router

app = FastAPI()

app.include_router(sales_router)