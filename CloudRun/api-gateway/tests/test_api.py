import requests

   

if __name__ == "__main__":
    method = "chat"
    #url = f"http://127.0.0.1:8080/api/{method}"
    url = f"https://api-gateway-227719466535.us-central1.run.app/api/{method}"
    data = {
        "session_id": "5846199532152422400",
        "message": "do u remember what i just said"
    }

    response = requests.post(url, json=data)
    with open("response.json", "w") as f:
        f.write(response.text)

    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())