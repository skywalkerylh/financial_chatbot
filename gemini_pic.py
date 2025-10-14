from google.cloud import storage, aiplatform
from vertexai.preview.generative_models import GenerativeModel, Part

# 設定
PROJECT_ID = "tma-term-project"
LOCATION = "us-central1"  # 或 "asia-northeast1"
MODEL_NAME = "gemini-1.5-pro"

aiplatform.init(project=PROJECT_ID, location=LOCATION)

# 從 GCS 讀圖片
def read_image_from_gcs(bucket_name, image_path):
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(image_path)
    return blob.download_as_bytes()

# 呼叫 Gemini 模型
def analyze_image(bucket_name, image_path, question="請描述這張圖片的內容"):
    img_bytes = read_image_from_gcs(bucket_name, image_path)
    model = GenerativeModel(MODEL_NAME)
    prompt = [
        Part.from_data(img_bytes, mime_type="image/png"),
        Part.from_text(question)
    ]
    response = model.generate_content(prompt)
    print("🔍 Gemini 回應內容：\n")
    print(response.text)

# 測試
if __name__ == "__main__":
    bucket = "purchasing-concierge-tma-term-project"
    image_path = "picture/0804-1.png"
    analyze_image(bucket, image_path)
