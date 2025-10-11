from fastapi import FastAPI
from routers import api
import uvicorn

app = FastAPI()

# load router /api/<method_name>
app.include_router(api.router, prefix="/api", tags=["Agent API"])

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)

# 啟動服務的命令（在終端執行）
# uvicorn main:app --reload 
# 直接啟動
# python main.py
