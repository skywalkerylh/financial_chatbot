# 使用一個較新的 Python 基礎映像檔，slim 版本較小
FROM python:3.12-slim

# 設定工作目錄
WORKDIR /app

# 將你的 requirements.txt 檔案複製到容器中
# 這一行很重要，確保在執行 pip install 之前，requirements.txt 已經存在於容器內
COPY requirements.txt .

# 安裝所有 Python 依賴項
# --no-cache-dir 減少映像檔大小
# -r requirements.txt 從指定文件安裝
RUN pip install --no-cache-dir -r requirements.txt

# 將應用程式的所有其他程式碼複製到容器中
# 注意：這個 COPY 應該在 pip install 之後，以利用 Docker 的層快取
COPY . .

# 宣告容器將在 8080 端口監聽
EXPOSE 8080

# 設定 Python 緩衝，讓日誌能即時輸出
ENV PYTHONUNBUFFERED=1

# 定義容器啟動時執行的命令
# 這會使用 uvicorn 來啟動你的 FastAPI 應用
# 假設你的 FastAPI 應用程式實例在 main.py 中被命名為 'app'
ENTRYPOINT ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
