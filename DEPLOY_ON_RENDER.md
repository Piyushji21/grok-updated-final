# Deploying NEOPIE AI on Render

This project is pre-configured for Render. Follow these steps to deploy your AI interface.

## Prerequisites
- A GitHub account
- A Render account (https://render.com)
- A valid Proxy URL (Required for the AI to work)

## Deployment Steps

1. **Upload to GitHub**
   - Create a new repository on GitHub.
   - Extract the contents of `render1.zip`.
   - Push the extracted files to your new repository.

2. **Create Web Service on Render**
   - Go to the [Render Dashboard](https://dashboard.render.com).
   - Click **New +** -> **Web Service**.
   - Connect your GitHub repository.

3. **Configure Settings**
   - Render should automatically detect the `render.yaml` file in the repository.
   - If it asks, ensure the following settings:
     - **Runtime:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `python api_server.py`
   - Click **Create Web Service**.

4. **Set Environment Variables (Optional)**
   - The app runs on port 10000 by default (Render handles this automatically).
   - You don't strictly need to set environment variables unless you customized the code.

## Post-Deployment
1. Once deployed, open your Render URL (e.g., `https://neopie-ai.onrender.com`).
2. You will see the **NEOPIE AI** interface.
3. **IMPORTANT:** On the first launch, or in the settings (if implemented), you must ensure a valid **Proxy** is being used. The backend `api_server.py` expects a proxy.
   - By default, the frontend uses a hardcoded proxy for testing (`http://198.105.101.146:8080`). You may need to update this in the code or via a UI setting if that proxy dies.

## Troubleshooting
- **"Internal Server Error"**: Usually means the Proxy is invalid or blocked. Check the Render logs.
- **"Application Error"**: Check if the build command failed or if Python dependencies are missing.
