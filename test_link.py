from google.cloud import storage
import pandas as pd
from io import BytesIO

# 設定 bucket 名稱與檔案名稱
bucket_name = "purchasing-concierge-tma-term-project"
file_name = "link.xlsx"

# 初始化 GCS client（Cloud Shell 內已自動綁定專案授權）
client = storage.Client()
bucket = client.bucket(bucket_name)
blob = bucket.blob(file_name)

# 下載 Excel 檔案
data = blob.download_as_bytes()

# 用 pandas 讀取 Excel
df = pd.read_excel(BytesIO(data))

# 顯示內容
print("✅ 成功讀取 Excel，前五筆資料如下：")
print(df.head())

# 驗證欄位
if "url" in df.columns:
    print("\n✅ 有找到 'url' 欄位，前幾筆資料：")
    print(df["url"].head())
else:
    print("\n⚠️ 沒找到 'url' 欄位，請確認欄位名稱。")
