import requests
import json

def test_gstin_api():
    url = "http://localhost:5000/api/gstin/details"
    payload = {"gstin": "21AAXXXXXXXXXXX"}
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Pretty-print the JSON response
        try:
            pretty_json = json.dumps(response.json(), indent=4)
            print(pretty_json)
        except json.JSONDecodeError:
            print("Response is not in JSON format:")
            print(response.text)

    except requests.exceptions.HTTPError as errh:
        print(f"Http Error: {errh}")
        print(f"Response Body: {response.text}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Error Connecting: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout Error: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Something went wrong: {err}")

if __name__ == "__main__":
    test_gstin_api()
