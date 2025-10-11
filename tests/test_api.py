import requests

   

if __name__ == "__main__":
    method = "chat"
    url = f"http://127.0.0.1:8000/api/{method}"
    data = {
        "session_id": "7229086092731875328",
        "message": "do you remeber what i just said? "
    }

    response = requests.post(url, json=data)
    with open("response.json", "w") as f:
        f.write(response.text)

    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())