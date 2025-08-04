from flask import Flask, request, jsonify, render_template
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config["JSONIFY_PRETTYPRINT_REGULAR"] = True

GRIDLINES_API_KEY = os.getenv("GRIDLINES_API_KEY")
GRIDLINES_GSTIN_URL = "https://api.gridlines.io/gstin-api/fetch-detailed"
GRIDLINES_COMPANY_URL = "https://api.gridlines.io/mca-api/fetch-company"
GRIDLINES_MOBILE_URL = "https://api.gridlines.io/gstin-api/fetch-by-mobile"
GRIDLINES_NAME_URL = "https://api.gridlines.io/gstin-api/fetch-by-name"

@app.route("/")
def index():
    return render_template("index.html")



@app.route("/api/gstin/details", methods=["POST"])
def get_gstin_details():
    if not GRIDLINES_API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    data = request.get_json()
    gstin = data.get("gstin")

    if not gstin:
        return jsonify({"error": "GSTIN is required"}), 400

    headers = {
        "X-API-Key": GRIDLINES_API_KEY,
        "X-Auth-Type": "API-Key",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    payload = {
        "gstin": gstin,
        "consent": "Y" 
    }

    try:
        response = requests.post(GRIDLINES_GSTIN_URL, headers=headers, json=payload)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.HTTPError as errh:
        return jsonify({"error": f"Http Error: {errh}", "details": response.text}), response.status_code
    except requests.exceptions.ConnectionError as errc:
        return jsonify({"error": f"Error Connecting: {errc}"}), 503
    except requests.exceptions.Timeout as errt:
        return jsonify({"error": f"Timeout Error: {errt}"}), 504
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Something went wrong: {err}"}), 500

@app.route("/api/company/details", methods=["POST"])
def get_company_details():
    if not GRIDLINES_API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    data = request.get_json()
    company_id = data.get("company_id")

    if not company_id:
        return jsonify({"error": "Company ID is required"}), 400

    headers = {
        "X-API-Key": GRIDLINES_API_KEY,
        "X-Auth-Type": "API-Key",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    payload = {
        "company_id": company_id,
        "consent": "Y"
    }

    try:
        response = requests.post(GRIDLINES_COMPANY_URL, headers=headers, json=payload)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.HTTPError as errh:
        return jsonify({"error": f"Http Error: {errh}", "details": response.text}), response.status_code
    except requests.exceptions.ConnectionError as errc:
        return jsonify({"error": f"Error Connecting: {errc}"}), 503
    except requests.exceptions.Timeout as errt:
        return jsonify({"error": f"Timeout Error: {errt}"}), 504
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Something went wrong: {err}"}), 500


@app.route("/api/gstin/by-mobile", methods=["POST"])
def get_gstin_by_mobile():
    if not GRIDLINES_API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    data = request.get_json()
    mobile_number = data.get("mobile_number")

    if not mobile_number:
        return jsonify({"error": "Mobile number is required"}), 400

    headers = {
        "X-API-Key": GRIDLINES_API_KEY,
        "X-Auth-Type": "API-Key",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    payload = {
        "mobile_number": mobile_number,
        "consent": "Y"
    }

    try:
        response = requests.post(GRIDLINES_MOBILE_URL, headers=headers, json=payload)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.HTTPError as errh:
        return jsonify({"error": f"Http Error: {errh}", "details": response.text}), response.status_code
    except requests.exceptions.ConnectionError as errc:
        return jsonify({"error": f"Error Connecting: {errc}"}), 503
    except requests.exceptions.Timeout as errt:
        return jsonify({"error": f"Timeout Error: {errt}"}), 504
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Something went wrong: {err}"}), 500


@app.route("/api/gstin/by-name", methods=["POST"])
def get_gstin_by_name():
    if not GRIDLINES_API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    data = request.get_json()
    company_name = data.get("company_name")

    if not company_name:
        return jsonify({"error": "Company name is required"}), 400

    headers = {
        "X-API-Key": GRIDLINES_API_KEY,
        "X-Auth-Type": "API-Key",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    payload = {
        "company_name": company_name,
        "consent": "Y"
    }

    try:
        response = requests.post(GRIDLINES_NAME_URL, headers=headers, json=payload)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.HTTPError as errh:
        return jsonify({"error": f"Http Error: {errh}", "details": response.text}), response.status_code
    except requests.exceptions.ConnectionError as errc:
        return jsonify({"error": f"Error Connecting: {errc}"}), 503
    except requests.exceptions.Timeout as errt:
        return jsonify({"error": f"Timeout Error: {errt}"}), 504
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Something went wrong: {err}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
