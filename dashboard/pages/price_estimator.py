import streamlit as st
import pandas as pd
import sys
import os
import random


sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
)


from src.simulation.simulation import get_base_fare, get_elasticity, call_api

st.title("🚕 Ride Price Estimator")

# -------------------------------
# Location → Zone mapping
# -------------------------------
location_zone_map = {
    "Indiranagar": "city_center",
    "MG Road": "city_center",
    "Whitefield": "residential",
    "Electronic City": "residential",
    "Airport": "remote"
}

# -------------------------------
# Dummy distances (for now)
# -------------------------------
route_distance = {
    ("Indiranagar", "Whitefield"): 12,
    ("Whitefield", "Airport"): 28,
    ("Indiranagar", "Airport"): 35,
    ("MG Road", "Airport"): 33,
    ("Electronic City", "MG Road"): 18
}

# -------------------------------
# Inputs
# -------------------------------
pickup = st.selectbox("Pickup Location", list(location_zone_map.keys()))
drop = st.selectbox("Drop Location", list(location_zone_map.keys()))
hour = st.slider("Select Hour", 0, 23, 9)

# -------------------------------
# Estimate button
# -------------------------------
if st.button("Estimate Price"):

    # Zone (based on pickup)
    zone_type = location_zone_map[pickup]

    # Distance
    distance_km = route_distance.get((pickup, drop), random.uniform(5, 15))

    # Simulated demand/supply (simple version)
    num_requests = random.randint(80, 150)
    num_drivers = random.randint(50, 100)

    # API call
    payload = {
        "day": 1,
        "hour": hour,
        "day_of_week": 2,
        "is_event": 0,
        "num_requests": num_requests,
        "num_drivers": num_drivers,
        "zone_type_city_center": 1 if zone_type == "city_center" else 0,
        "zone_type_remote": 1 if zone_type == "remote" else 0,
        "zone_type_residential": 1 if zone_type == "residential" else 0,
        "weather_rain": 0
    }

    result = call_api(payload)
    surge = min(result.get("surge_multiplier", 1), 2.0)

    # Elasticity effect
    elasticity = get_elasticity(zone_type)
    demand_factor = max(0.5, 1 - elasticity * (surge - 1))

    adjusted_requests = int(num_requests * demand_factor)

   
    # Pricing
    base_fare = get_base_fare(zone_type)

# realistic per km rates
    per_km_rate_map = {
    "city_center": 12,
    "residential": 10,
    "remote": 14
}

    per_km_rate = per_km_rate_map[zone_type]

    fare = (base_fare + per_km_rate * distance_km) * surge

    # -------------------------------
    # Output
    # -------------------------------
    st.subheader("💰 Estimated Price")

    st.write(f"📍 Route: {pickup} → {drop}")
    st.write(f"📏 Distance: {round(distance_km, 2)} km")
    st.write(f"⚡ Surge: {round(surge, 2)}x")

    st.write(f"🚕 Estimated Fare: ₹{round(fare, 2)}")

    st.write("---")

