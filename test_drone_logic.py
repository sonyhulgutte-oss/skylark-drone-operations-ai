from sheets_service import read_sheet, assign_drone_to_mission
from core_logic import (
    is_drone_available,
    is_weather_compatible,
    is_drone_same_location,
    rank_drone
)

drones = read_sheet("Drone_Fleet")
missions = read_sheet("Missions")

mission = missions[0]

print("\n==============================")
print("Testing Drone Allocation for:", mission["project_id"])
print("Weather:", mission["weather_forecast"])
print("==============================")

matched_drones = []

for drone in drones:

    if not is_drone_available(drone):
        continue

    # STRICT location filter
    if not is_drone_same_location(drone, mission):
        print(f"{drone['drone_id']} ❌ Rejected (Location mismatch)")
        continue

    # Weather filter
    if not is_weather_compatible(drone, mission["weather_forecast"]):
        print(f"{drone['drone_id']} ❌ Rejected (Weather incompatibility)")
        continue

    score = rank_drone(drone)

    matched_drones.append({
        "drone_id": drone["drone_id"],
        "score": score
    })

matched_drones.sort(key=lambda x: x["score"], reverse=True)

print("\n--- FINAL DRONE MATCHES ---")

if not matched_drones:
    print("No drones available.")
else:
    best = matched_drones[0]

    print("🔥 AUTO-ASSIGNING BEST DRONE")
    print("Drone:", best["drone_id"])

    success = assign_drone_to_mission(best["drone_id"], mission["project_id"])

    if success:
        print("✅ Drone successfully assigned and sheet updated!")
    else:
        print("❌ Drone assignment failed.")
