from fastapi import FastAPI
from routers import api

app = FastAPI()

# load router /api/<method_name>
app.include_router(api.router, prefix="/api", tags=["Agent API"])

# 啟動服務的命令（在終端執行）
# uvicorn main:app --reload