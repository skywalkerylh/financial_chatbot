from google.cloud import storage
from PIL import Image
from io import BytesIO

# 🔹 設定 bucket 名稱與資料夾路徑
bucket_name = "purchasing-concierge-tma-term-project"
folder_prefix = "picture/"  # 假設圖片都在 images/ 底下，例如 images/2025-10-13_xxx.jpg

# 建立 GCS client
client = storage.Client()
bucket = client.bucket(bucket_name)

# 🔹 列出指定資料夾內所有檔案
print(f"📂 列出 {bucket_name}/{folder_prefix} 底下的圖片：")
blobs = bucket.list_blobs(prefix=folder_prefix)

image_files = [b.name for b in blobs if b.name.lower().endswith((".jpg", ".jpeg", ".png"))]
print(f"共找到 {len(image_files)} 張圖片\n")

# 🔹 顯示前幾個檔案名稱
for name in image_files[:5]:
    print(f"🖼️ {name}")

# 🔹 測試讀取第一張圖片
if image_files:
    print("\n✅ 嘗試讀取第一張圖片內容...")
    blob = bucket.blob(image_files[0])
    img_bytes = blob.download_as_bytes()
    img = Image.open(BytesIO(img_bytes))
    print(f"圖片格式：{img.format}, 大小：{img.size}")
else:
    print("⚠️ 沒找到任何圖片檔！請檢查資料夾名稱或副檔名。")
