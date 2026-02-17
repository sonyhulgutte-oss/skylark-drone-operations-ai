from sheets_service import (
    read_sheet,
    assign_pilot_to_mission,
    assign_drone_to_mission
)
from core_logic import *

def run_assignment(project_id):

    pilots = read_sheet("Pilot_Roster")
    drones = read_sheet("Drone_Fleet")
    missions = read_sheet("Missions")

    mission = next((m for m in missions if m["project_id"] == project_id), None)

    if not mission:
        return f"❌ Mission {project_id} not found."

    response = []
    response.append(f"MISSION: {mission['project_id']}")
    response.append(f"Location: {mission['location']}")
    response.append(f"Weather: {mission['weather_forecast']}")

    required_skills = mission.get("required_skills", "").split(",")
    required_certs = mission.get("required_certs", "").split(",")
    budget = float(mission["mission_budget_inr"])

    matched_pilots = []

    for pilot in pilots:

        if not is_pilot_available(pilot):
            continue

        if not is_same_location(pilot, mission):
            continue

        if not has_required_skills(pilot, required_skills):
            continue

        if not has_required_certifications(pilot, required_certs):
            continue

        cost = calculate_pilot_cost(pilot, mission)

        if cost > budget:
            continue

        score = rank_pilot(pilot)
        matched_pilots.append({"name": pilot["name"], "cost": cost, "score": score})

    if not matched_pilots:
        return "🚨 No valid pilot available."

    best_pilot = sorted(matched_pilots, key=lambda x: x["score"], reverse=True)[0]

    assign_pilot_to_mission(best_pilot["name"], project_id)

    response.append(f"✅ Assigned Pilot: {best_pilot['name']} (Cost: {best_pilot['cost']})")

    matched_drones = []

    for drone in drones:

        if not is_drone_available(drone):
            continue

        if not is_drone_same_location(drone, mission):
            continue

        if not is_weather_compatible(drone, mission["weather_forecast"]):
            continue

        matched_drones.append(drone)

    if not matched_drones:
        response.append("🚨 No weather-compatible drone available.")
        return "\n".join(response)

    best_drone = matched_drones[0]
    assign_drone_to_mission(best_drone["drone_id"], project_id)

    response.append(f"✅ Assigned Drone: {best_drone['drone_id']}")
    response.append("🎉 Mission successfully coordinated.")

    return "\n".join(response)
