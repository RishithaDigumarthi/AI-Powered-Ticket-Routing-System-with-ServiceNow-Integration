import requests
from requests.auth import HTTPBasicAuth

from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("ticket_model.pkl", "rb"))

SN_INSTANCE = "https://dev388203.service-now.com"
SN_USER = "admin"
SN_PASS = ".........."

team_mapping = {
    "Network": "Network Team",
    "Hardware": "Hardware Team",
    "Software": "Software Team"
}

group_mapping = {
    "Network": "ATF_TestGroup_Network",
    "Hardware": "Application Development",
    "Software": "Application Development"
}

def create_servicenow_incident(description, category):
    url = f"{SN_INSTANCE}/api/now/table/incident"

    payload = {
        "short_description": description,
        "category": category.lower(),
        "assignment_group": group_mapping[category],
        "description": f"Predicted by AI model as {category}"
    }

    response = requests.post(
        url,
        auth=HTTPBasicAuth(SN_USER, SN_PASS),
        headers={"Content-Type": "application/json"},
        json=payload
    )

    return response.json()

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    text = data["description"]

    category = model.predict([text])[0]

    incident = create_servicenow_incident(text, category)

    result = {
        "category": category,
        "assigned_team": team_mapping[category],
        "incident": incident
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)