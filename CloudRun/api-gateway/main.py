from fastapi import FastAPI
from routers import api
import uvicorn
import os 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["null"],               # 允許 file:// 產生的 null origin
    allow_credentials=False,              # 建議關掉；若一定要用 cookie 再改 True
    allow_methods=["GET","POST","OPTIONS"],
    allow_headers=["*"],
)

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
