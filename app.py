import os
import requests
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")
IBM_URL = "https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2023-05-29"

# Function to get IAM Access Token
def get_access_token():
    url = "https://iam.cloud.ibm.com/identity/token"

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
        "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
        "apikey": IBM_API_KEY
    }

    response = requests.post(url, headers=headers, data=data)

    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        st.error("Failed to get IBM IAM Token")
        st.write(response.text)
        return None

# Function to call Granite model
def get_career_advice(user_prompt):
    token = get_access_token()

    if not token:
        return "Unable to authenticate."

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    body = {
        "project_id": IBM_PROJECT_ID,
        "model_id": "ibm/granite-4-h-small",
        "messages": [
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    }

    response = requests.post(IBM_URL, headers=headers, json=body)

    if response.status_code == 200:
        result = response.json()

        try:
            return result["choices"][0]["message"]["content"]
        except Exception:
            return str(result)

    else:
        return f"Error {response.status_code}: {response.text}"

# Streamlit UI
st.set_page_config(page_title="CareerPilot AI")

st.title("🎓 CareerPilot AI")
st.write("Ask career-related questions and get AI guidance powered by IBM Granite.")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: Which skills should I learn to become an AI Engineer?"
)

if st.button("Get Career Advice"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating response..."):
            answer = get_career_advice(question)

        st.subheader("Career Guidance")
        st.write(answer)