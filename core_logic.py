def is_pilot_available(pilot):
    return pilot["status"] == "Available"

def is_same_location(pilot, mission):
    return pilot["location"] == mission["location"]

def has_required_skills(pilot, required_skills):
    if not required_skills or required_skills == ['']:
        return True
    pilot_skills = [s.strip() for s in pilot["skills"].split(",")]
    return all(skill.strip() in pilot_skills for skill in required_skills)

def has_required_certifications(pilot, required_certs):
    if not required_certs or required_certs == ['']:
        return True
    pilot_certs = [c.strip() for c in pilot["certifications"].split(",")]
    return all(cert.strip() in pilot_certs for cert in required_certs)

def calculate_pilot_cost(pilot, mission):
    days = 1
    return days * float(pilot["daily_rate_inr"])

def rank_pilot(pilot):
    return 5

def is_drone_available(drone):
    return drone["status"] == "Available"

def is_drone_same_location(drone, mission):
    return drone["location"] == mission["location"]

def is_weather_compatible(drone, weather):
    if weather == "Rainy":
        return drone["weather_rating"] in ["IP43", "IP67"]
    return True
