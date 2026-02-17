Skylark Drone Operations AI Agent
📌 Overview

This project implements an AI-powered Drone Operations Coordinator Agent for Skylark Drones.

The agent automates:

Pilot roster management

Assignment coordination

Drone inventory tracking

Conflict detection

Urgent reassignment suggestions

It integrates with Google Sheets (2-way sync) and exposes a FastAPI-based conversational API.

🏗 Architecture

User → FastAPI → Assignment Engine → Google Sheets
↓
Conflict Detection & Reassignment Logic

⚙️ Tech Stack

Backend: FastAPI

Data Source: Google Sheets (via gspread)

Language: Python 3.12

Deployment: Railway / Render (Cloud Ready)

📂 Project Structure
app.py                  # FastAPI API layer
assignment_engine.py    # Core assignment & reassignment logic
core_logic.py           # Filtering & ranking logic
sheets_service.py       # Google Sheets integration
requirements.txt

🔄 Google Sheets Integration
Reads From:

Pilot_Roster

Drone_Fleet

Missions

Writes To:

Pilot status updates

Drone status updates

Current assignments

2-way sync is fully implemented.

🚀 Core Features Implemented
1️⃣ Roster Management

Query pilot availability

Skill & certification filtering

Location filtering

Budget enforcement

Availability validation

Status updates (sync to Google Sheets)

2️⃣ Assignment Tracking

Match pilots to missions

Match drones to missions

Weather compatibility filtering

Track active assignments

Urgent reassignment suggestions

3️⃣ Drone Inventory

Filter by availability

Weather resistance enforcement

Maintenance blocking

Location validation

Deployment tracking

4️⃣ Conflict Detection

The agent detects:

Double booking

Skill mismatch

Budget overruns

Weather risk conflicts

Location mismatch

Maintenance conflicts

⚡ Urgent Reassignment Logic

If no pilot is available:

The system checks currently assigned pilots

Compares mission priorities (High > Medium > Low)

Suggests reassignment from lower-priority missions

This interpretation is documented in the Decision Log.

🌐 Running Locally
Install Dependencies
pip install -r requirements.txt

Start Server
python -m uvicorn app:app --reload

Open Swagger UI
http://127.0.0.1:8000/docs

📡 Example API Request

POST /assign

{
  "project_id": "PRJ001"
}

🛡 Error Handling

Graceful handling of:

Missing missions

Budget violations

No pilot available

No drone available

Urgent reassignment suggestions

🔮 Future Improvements

With more time, I would add:

True date-overlap detection

Real-time weather API integration

Travel cost estimation

Slack/Email alerts

Interactive dashboard

ML-based ranking instead of rule-based scoring

📎 Submission Notes

This solution demonstrates:

High-context operational coordination

Conflict detection & resolution

Intelligent reassignment logic

Clean API design

Cloud-ready architecture

🏁 End