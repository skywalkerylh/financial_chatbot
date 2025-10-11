from fastapi import FastAPI
from routers import api
import uvicorn
import os 

app = FastAPI()

# load router /api/<method_name>
app.include_router(api.router, prefix="/api", tags=["Agent API"])

#if __name__ == "__main__":
#    port = os.environ.get("PORT", 8080)
#    print(os.environ.get("PORT"))
#    uvicorn.run(app, host="0.0.0.0", port=port)

# 啟動服務的命令（在終端執行）
# uvicorn main:app --reload 
# 直接啟動
# python main.py
