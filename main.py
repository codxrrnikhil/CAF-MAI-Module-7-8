from fastapi import FastAPI

# Import routers from both modules
from module7.app.api import router as router
from module8.app.api import router as decision_router

app = FastAPI(title="Unified AI System")

# Mount Module 7
app.include_router(context_router, prefix="/context", tags=["Module 7"])

# Mount Module 8
app.include_router(decision_router, prefix="/decision", tags=["Module 8"])