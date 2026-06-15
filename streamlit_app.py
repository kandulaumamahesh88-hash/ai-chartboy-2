from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
import os

app = FastAPI(
    title="Aura AI Assistant",
    version="1.0.0",
    description="A deployable web entry point for the AI chatbot project."
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>Aura AI Assistant</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      margin: 0;
      background: linear-gradient(135deg, #020617, #111827, #1d4ed8);
      color: #f8fafc;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .card {
      max-width: 720px;
      width: 90%;
      background: rgba(2, 6, 23, 0.82);
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 20px;
      padding: 32px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    }
    h1 { margin-top: 0; font-size: 32px; }
    p { line-height: 1.6; color: #cbd5e1; }
    .badge {
      display: inline-block;
      background: rgba(56, 189, 248, 0.18);
      color: #bae6fd;
      border: 1px solid rgba(56, 189, 248, 0.3);
      border-radius: 999px;
      padding: 6px 10px;
      font-size: 13px;
      margin-bottom: 12px;
    }
  </style>
</head>
<body>
  <div class=\"card\">
    <div class=\"badge\">✅ Vercel-ready deployment</div>
    <h1>Aura AI Assistant</h1>
    <p>This app is now configured as a deployable web entry point for Vercel.</p>
    <p>The full Streamlit chatbot experience is preserved in the project and can be run locally with the Streamlit entry file.</p>
  </div>
</body>
</html>
"""


@app.get("/health")
def health():
    return JSONResponse({"status": "ok", "message": "Aura AI Assistant is running"})
