# GitHub Setup Guide

Follow these steps to push the 3D Hub project to GitHub.

---

## Step 1: Create GitHub Repo

1. Go to https://github.com/new
2. **Repository name**: `3d-hub`
3. **Description**: "Trading visualization platform — Order Flow, AMT, Volume Profile"
4. **Public** (so team can access)
5. **Skip** "Initialize with README" (we have one)
6. Click **Create repository**

---

## Step 2: Push Code to GitHub

In PowerShell, from `C:\Users\copie\3d-hub`:

```powershell
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Order Flow module + 3D visualization"

# Add GitHub remote (replace USERNAME)
git remote add origin https://github.com/USERNAME/3d-hub.git

# Push to main branch
git branch -M main
git push -u origin main
```

---

## Step 3: Share with Team

Send to Discord/Slack:

```
🚀 Project 3D Interactive Hub is LIVE!

GitHub: https://github.com/USERNAME/3d-hub
Collaboration Doc: https://github.com/USERNAME/3d-hub/blob/main/ORDER_FLOW_MODULE.md

Quick Start:
1. git clone https://github.com/USERNAME/3d-hub.git
2. cd 3d-hub/backend
3. pip install -r requirements.txt
4. python etl/etl.py
5. uvicorn app.main:app --reload
6. Open http://127.0.0.1:8000/

Tasks:
- Gemini: Implement live order stream
- ChatGPT: Define volume profile algorithm
- Codex: WebSocket live updates
- VS Code: Keep tests passing + review PRs
```

---

## Step 4: Future Pushes

Each time you update code:

```powershell
git add .
git commit -m "Description of changes"
git push
```

---

Done! 🎉
