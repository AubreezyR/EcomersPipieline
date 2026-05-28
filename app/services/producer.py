import requests
from app.generators.event_gen import generate_event

URL = "http://127.0.0.1:8000/events"

def send_event():
    payload = {
        "event":generate_event()
    }
    response = requests.post(URL,json=payload)

    return response.status_code == 200

if __name__ == "__main__":
    print(send_event())