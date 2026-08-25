# Smart Attendance System

AI-based student attendance system using React, Flask, Python and OpenCV.

## Run the backend

Use Python 3.12 or 3.13 for the camera dependency. Python 3.14 is not supported by the pinned OpenCV wheel. From the project root, create and activate a virtual environment, then install the pinned dependencies:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

The backend health check is available at `http://127.0.0.1:5000/api/health`.

## Run the frontend

In a second terminal:

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the URL printed by Vite, usually `http://localhost:5173`. The Vite proxy forwards `/api` requests to the Flask server.

Student registration requires a working local camera and browser camera permission. Photos are captured in the browser and processed by Flask.

## Deploy a live test link

This repository includes `render.yaml` for a single Render web service. In Render, choose **New > Blueprint**, connect this GitHub repository, and deploy it. Render will build the React frontend and Flask backend together. Share the HTTPS URL Render provides; testers can register students and take attendance after allowing camera access.
