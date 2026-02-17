from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from assignment_engine import run_assignment
from sheets_service import read_sheet
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")

class ChatRequest(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat")
def chat(request: ChatRequest):
    msg = request.message.lower()

    # Assign mission
    match = re.search(r"prj\d+", msg)
    if match:
        project_id = match.group().upper()
        result = run_assignment(project_id)
        return {"response": result}

    # Available pilots
    if "available pilot" in msg:
        pilots = read_sheet("Pilot_Roster")
        available = [p["name"] for p in pilots if p["status"] == "Available"]
        return {"response": "Available Pilots:\n" + "\n".join(available)}

    # Available drones
    if "available drone" in msg:
        drones = read_sheet("Drone_Fleet")
        available = [d["drone_id"] for d in drones if d["status"] == "Available"]
        return {"response": "Available Drones:\n" + "\n".join(available)}

    return {
        "response": "I can help with:\n"
        "- Assign PRJ001\n"
        "- Show available pilots\n"
        "- Show available drones"
    }
