from sheets_service import read_sheet
from core_logic import (
    is_pilot_available,
    calculate_pilot_cost,
    has_required_skills,
    has_required_certifications,
    is_available_by_date,
    is_same_location,
    rank_pilot
)

# Load data
pilots = read_sheet("Pilot_Roster")
missions = read_sheet("Missions")

# Select first mission
mission = missions[0]

budget = float(mission["mission_budget_inr"])

print("\n==============================")
print("Testing Mission:", mission["project_id"])
print("Mission Budget:", budget)
print("==============================")

required_skills = []
if mission.get("required_skills"):
    required_skills = [s.strip() for s in mission["required_skills"].split(",")]

required_certs = []
if mission.get("required_certs"):
    required_certs = [c.strip() for c in mission["required_certs"].split(",")]

matched_pilots = []

for pilot in pilots:

    # Status + assignment check
    if not is_pilot_available(pilot):
        continue

    # Date availability
    if not is_available_by_date(pilot, mission):
        continue

    # Skill check
    if not has_required_skills(pilot, required_skills):
        continue

    # Certification check
    if not has_required_certifications(pilot, required_certs):
        continue

    cost = float(calculate_pilot_cost(pilot, mission))

    # 🔴 STRICT LOCATION FILTER
    if not is_same_location(pilot, mission):
        print(f"{pilot['name']} ❌ Rejected (Location mismatch)")
        continue

    # 🔴 STRICT BUDGET FILTER
    if cost > budget:
        print(f"{pilot['name']} ❌ Rejected (Budget Exceeded)")
        continue

    score = rank_pilot(pilot, mission, cost)

    matched_pilots.append({
        "name": pilot["name"],
        "cost": cost,
        "score": score
    })

# Sort best first
matched_pilots.sort(key=lambda x: x["score"], reverse=True)

print("\n--- FINAL MATCHES ---")

if not matched_pilots:
    print("No pilots match mission constraints.")
else:
    for p in matched_pilots:
        print("\nPilot:", p["name"])
        print("Score:", p["score"])
        print("Cost:", p["cost"])
        print("✅ Approved")
print("\n--- FINAL MATCHES ---")

if not matched_pilots:
    print("No pilots match mission constraints.")
else:
    best = matched_pilots[0]

    print("\n🔥 AUTO-ASSIGNING BEST PILOT")
    print("Pilot:", best["name"])
    print("Score:", best["score"])
    print("Cost:", best["cost"])

    from sheets_service import assign_pilot_to_mission

    success = assign_pilot_to_mission(best["name"], mission["project_id"])

    if success:
        print("✅ Pilot successfully assigned and sheet updated!")
    else:
        print("❌ Assignment failed.")
