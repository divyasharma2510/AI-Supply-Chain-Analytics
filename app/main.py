from fastapi import FastAPI
from app.routers import data_routes
from app.routers import analytic_routes

app = FastAPI(title="AI Supply Chain System")

app.include_router(data_routes.router)
app.include_router(analytic_routes.router)