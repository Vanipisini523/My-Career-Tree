# Team Setup Guide - Career Path Recommendation System

## Quick Start for Team Members

### Required Versions

- **Python**: 3.10.10
- **Node**: v24.11.1
- **npm**: Comes with Node.js

**Current System Versions:**

- Python 3.10.10
- Node.js v24.11.1

## Installation Steps

### Step 1: Python Machine Learning Server

```bash
cd "machine model"
pip install flask==3.0.0 pandas==2.1.4 numpy==1.24.3 scikit-learn==1.3.2
```

### Step 2: Backend Server (Node.js)

```bash
cd backend
npm install
```

### Step 3: Frontend (React App)

```bash
cd ..  # Go back to root directory
npm install
```

## How to Run

### Option 1: Windows (Easy)

```bash
start_app.bat
```

### Option 2: Manual (3 Terminals)

```bash
# Terminal 1: ML Server
cd "machine model" && python ml_server.py

# Terminal 2: Backend Server
cd backend && npm start

# Terminal 3: Frontend
npm run dev
```

## Access the App

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5001
- **ML Server**: http://localhost:5000

## AI Chat Setup (Optional)

1. Download LM Studio from https://lmstudio.ai/
2. Install and open the app
3. Download "Meta-Llama-3-8B-Instruct" model
4. Start local server (port 1234)

## Deploy to GitHub Pages

### Quick Deploy:

```bash
# Windows
deploy.bat

# Mac/Linux
chmod +x deploy.sh && ./deploy.sh
```

### Manual Deploy:

```bash
npm run build
git add build/
git commit -m "Deploy to GitHub Pages"
git push origin gh-pages
```

## What Works Where

### GitHub Pages (Live Demo):

Complete frontend UI  
Career navigation  
Static recommendations  
All design and interactions

### Local Development (Full Features):

Everything above +  
AI chat functionality  
Live ML recommendations  
Real-time processing

## Important Notes

- **node_modules folders are excluded** from git (already in .gitignore)
- **Backend/ML servers needed** for full functionality
- **Environment variables** required for AI features (create `backend/.env`)
- **GitHub Pages** hosts only frontend (static files)
- **Current AI Model**: Meta-Llama-3-8B-Instruct (LM Studio)
- **⚠️ SECURITY**: Never commit real API keys to git! Use placeholder values

## Live Demo URL

After deployment: `https://[your-username].github.io/career-path-recommendation-system/`

## Quick Troubleshooting

| Issue                          | Solution                        |
| ------------------------------ | ------------------------------- |
| Frontend not loading           | `npm install` in root           |
| Backend connection error       | `npm install` in backend folder |
| ML recommendations not working | Check Python dependencies       |
| AI chat not responding         | Start LM Studio and load model  |

\*\*Ready to share with your team!
