# deploy api to cloudrun 
gcloud run deploy api-gateway \
    --source CloudRun/api-gateway \
    --port=8080 \
    --allow-unauthenticated \
    --min 1 \
    --region us-central1 \
    --clear-base-image \
    --update-env-vars GOOGLE_CLOUD_LOCATION=us-central1 \
    --update-env-vars GOOGLE_CLOUD_PROJECT=tma-term-project 