
from fastapi import FastAPI
from routes.interactions import router

app = FastAPI(title="AI-First CRM with LangGraph")
app.include_router(router)
