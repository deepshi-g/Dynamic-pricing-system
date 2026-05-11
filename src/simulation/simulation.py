import requests
import random

API_URL = "http://127.0.0.1:8000/predict"

COMMISSION = 0.2


# -------------------------------
# Base fare per zone
# -------------------------------
def get_base_fare(zone_type):
    if zone_type == "city_center":
        return 60
    elif zone_type == "residential":
        return 40
    else:
        return 50


# -------------------------------
# ✅ NEW: per km rate (realistic)
# -------------------------------
def get_per_km_rate(zone_type):
    return {
        "city_center": 12,
        "residential": 10,
        "remote": 14
    }[zone_type]


# -------------------------------
# Distance per zone
# -------------------------------
def get_distance(zone_type):
    if zone_type == "city_center":
        return random.uniform(2, 5)
    elif zone_type == "residential":
        return random.uniform(4, 10)
    else:
        return random.uniform(8, 15)


# -------------------------------
# Zone probability (time-based)
# -------------------------------
def get_zone(hour):
    if 7 <= hour <= 10 or 17 <= hour <= 21:
        return random.choices(
            ["city_center", "residential", "remote"],
            weights=[0.6, 0.3, 0.1]
        )[0]
    else:
        return random.choices(
            ["city_center", "residential", "remote"],
            weights=[0.3, 0.5, 0.2]
        )[0]


# -------------------------------
# Elasticity per zone
# -------------------------------
def get_elasticity(zone_type):
    return {
        "city_center": 0.15,
        "residential": 0.25,
        "remote": 0.35
    }[zone_type]


# -------------------------------
# Context
# -------------------------------
def generate_context(hour):
    if 17 <= hour <= 22:
        is_event = random.choices([0, 1], weights=[0.7, 0.3])[0]
    else:
        is_event = random.choices([0, 1], weights=[0.9, 0.1])[0]

    weather_rain = random.choices([0, 1], weights=[0.8, 0.2])[0]

    return is_event, weather_rain


# -------------------------------
# Demand/Supply (raw)
# -------------------------------
def simulate_hour(hour, is_event, weather_rain):

    if 7 <= hour <= 10:
        num_requests = random.randint(120, 200)
    elif 17 <= hour <= 21:
        num_requests = random.randint(150, 250)
    elif 0 <= hour <= 5:
        num_requests = random.randint(20, 60)
    else:
        num_requests = random.randint(60, 120)

    if is_event:
        num_requests = int(num_requests * random.uniform(1.2, 1.5))

    if weather_rain:
        num_requests = int(num_requests * random.uniform(1.1, 1.3))

    num_drivers = random.randint(40, 100)

    if weather_rain:
        num_drivers = int(num_drivers * random.uniform(0.7, 0.9))

    return num_requests, num_drivers


# -------------------------------
# API call
# -------------------------------
def call_api(payload):
    response = requests.post(API_URL, json=payload)
    return response.json()


# -------------------------------
# MAIN SIMULATION FUNCTION
# -------------------------------
def run_simulation():

    total_revenue = 0
    prev_requests = 100
    prev_drivers = 80

    hourly_data = []

    for hour in range(24):

        # Context
        is_event, weather_rain = generate_context(hour)

        # Raw demand/supply
        raw_requests, base_drivers = simulate_hour(hour, is_event, weather_rain)

        # Demand smoothing
        num_requests = int(0.7 * prev_requests + 0.3 * raw_requests)
        prev_requests = num_requests

        # Zone
        zone_type = get_zone(hour)

        # API prediction
        payload = {
            "day": 1,
            "hour": hour,
            "day_of_week": 2,
            "is_event": is_event,
            "num_requests": num_requests,
            "num_drivers": prev_drivers,
            "zone_type_city_center": 1 if zone_type == "city_center" else 0,
            "zone_type_remote": 1 if zone_type == "remote" else 0,
            "zone_type_residential": 1 if zone_type == "residential" else 0,
            "weather_rain": weather_rain
        }

        result = call_api(payload)
        surge = min(result.get("surge_multiplier", 1), 2.0)

        # -------------------------------
        # Demand elasticity
        # -------------------------------
        elasticity = get_elasticity(zone_type)
        demand_factor = max(0.5, 1 - elasticity * (surge - 1))
        num_requests = int(num_requests * demand_factor)

        # -------------------------------
        # Driver lag
        # -------------------------------
        target_drivers = int(base_drivers * (1 + 0.5 * (surge - 1)))

        adjustment_rate = 0.2
        num_drivers = int(
            prev_drivers + adjustment_rate * (target_drivers - prev_drivers)
        )

        prev_drivers = num_drivers

        # -------------------------------
        # Matching
        # -------------------------------
        match_efficiency = random.uniform(0.85, 0.98)

        rides_completed = int(min(num_requests, num_drivers) * match_efficiency)
        unmet_requests = max(0, num_requests - rides_completed)
        idle_drivers = max(0, num_drivers - rides_completed)

        # -------------------------------
        # ✅ FIXED PRICING (ONLY CHANGE)
        # -------------------------------
        base_fare = get_base_fare(zone_type)
        per_km_rate = get_per_km_rate(zone_type)
        distance_km = get_distance(zone_type)

        fare = (base_fare + distance_km * per_km_rate) * surge

        # -------------------------------
        # Revenue
        # -------------------------------
        gmv = rides_completed * fare
        platform_revenue = gmv * COMMISSION
        total_revenue += platform_revenue

        utilization = rides_completed / num_drivers if num_drivers else 0

        # -------------------------------
        # Store hourly data
        # -------------------------------
        hourly_data.append({
            "hour": hour,
            "zone": zone_type,
            "distance_km": round(distance_km, 2),
            "surge": round(surge, 3),
            "requests": num_requests,
            "drivers": num_drivers,
            "rides_completed": rides_completed,
            "unmet_requests": unmet_requests,
            "idle_drivers": idle_drivers,
            "fare": round(fare, 2),
            "revenue": round(platform_revenue, 2),
            "utilization": round(utilization, 3)
        })

    return {
        "total_revenue": total_revenue,
        "hourly": hourly_data
    }


# -------------------------------
# RUN (terminal mode)
# -------------------------------
if __name__ == "__main__":
    result = run_simulation()

    for row in result["hourly"]:
        print(row)