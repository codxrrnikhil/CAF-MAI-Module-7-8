from fastapi import FastAPI

from module8.app.api import router as decision_router
from module7.app.api import router as router   # 👈 ADD THIS

app = FastAPI(title="Unified AI Pipeline")

app.include_router(router)   # 👈 ADD THIS
app.include_router(decision_router)