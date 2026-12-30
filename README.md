# CareerPilot-AI

A lightweight Streamlit web app that provides career guidance by authenticating with **IBM Cloud IAM** and calling the **IBM Granite** model (`ibm/granite-4-h-small`) on **IBM watsonx.ai** via REST API.

## Tech Stack
- Python
- Streamlit
- `requests` (direct IAM + watsonx.ai REST calls)
- `python-dotenv`
- IBM Cloud IAM & IBM watsonx.ai (`ibm/granite-4-h-small`)

## Project Structure
```text
├── app.py             # Streamlit UI, IAM token request, watsonx chat REST call
├── requirements.txt   # Python dependencies
├── .env.example       # Template for required environment variables
└── .gitignore
```

## Setup & Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your IBM Cloud credentials:
   ```env
   IBM_API_KEY=your_ibm_cloud_api_key
   IBM_PROJECT_ID=your_watsonx_project_id
   ```
3. Launch the app:
   ```bash
   streamlit run app.py
   ```

## Current Limitations
- Requires valid IBM Cloud credentials (`IBM_API_KEY` and `IBM_PROJECT_ID`) to return model responses.
- Endpoint region is hardcoded to `us-south` (`https://us-south.ml.cloud.ibm.com/ml/v1/text/chat?version=2023-05-29`).
- Single-turn prompt/response flow (no conversation memory, system prompt, or request timeout configured yet).
- Dependency fix note: `requirements.txt` previously listed unused `ibm-watsonx-ai` and omitted `requests`.
