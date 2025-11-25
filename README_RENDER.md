# Grok AI Interface - Render Deployment

## Quick Deploy to Render

### Method 1: Direct Deploy (Recommended)

1. **Upload to GitHub:**
   - Create a new GitHub repository
   - Upload all files from this zip to the repository

2. **Deploy on Render:**
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will auto-detect the `render.yaml` configuration
   - Click "Create Web Service"

### Method 2: Manual Configuration

1. **Create Web Service:**
   - Go to Render Dashboard
   - Click "New +" → "Web Service"
   - Connect your repository

2. **Configure Settings:**
   - **Name:** grok-ai-interface
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python api_server.py`
   - **Plan:** Free (or choose your preferred plan)

3. **Environment Variables:**
   - Render automatically sets `PORT` environment variable
   - No additional env vars needed for basic setup

### Method 3: Deploy from ZIP

1. Extract this ZIP file
2. Push to your Git repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```
3. Follow Method 1 or Method 2

## How It Works

- The app automatically uses Render's `PORT` environment variable (defaults to 10000 if not set)
- Both frontend (index.html) and backend (FastAPI) run in a single web service
- The root route `/` serves the HTML interface
- The `/ask` endpoint handles AI requests

## Features

✅ Grok AI chat interface
✅ ChatGPT integration
✅ Streaming responses
✅ Image support (ChatGPT)
✅ Conversation history
✅ Proxy configuration

## Testing Locally

```bash
pip install -r requirements.txt
python api_server.py
```

Open browser at `http://localhost:10000`

## Important Notes

- You need a valid proxy server to use this service
- Free tier on Render may spin down after inactivity
- First request after spin-down may take 30-60 seconds

## Support

For issues, contact: [Telegram - NEOPIE_PROJECTS](https://t.me/neopie_projects)
