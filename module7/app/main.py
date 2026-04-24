from fastapi import FastAPI
from app.api import decision_router, router as context_router

app = FastAPI(title="Module 7 - Context Engine")

app.include_router(context_router)
app.include_router(decision_router)
