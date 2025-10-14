from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import api
import uvicorn
import os 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://responce.github.io",  # GitHub Pages 的 origin
        # "https://www.你的自訂網域",    # 如果有自訂網域，記得加上
        # "https://你的自訂網域",
        "null",                          # 仍想支援本機直接開檔案時
    ],
    allow_credentials=False,             # 只有「要帶 Cookie」才改 True
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*", "Authorization"],# 明確允許 Authorization
    expose_headers=["*"],                # 前端需要讀自訂回應標頭時可保留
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
