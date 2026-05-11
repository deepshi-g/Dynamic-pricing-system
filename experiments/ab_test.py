import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.simulation.simulation import simulate_hour, generate_context, get_zone, get_elasticity
from src.simulation.simulation import get_base_fare, get_distance, call_api
import random

COMMISSION = 0.2


def run_simulation(strategy="A"):
    total_revenue = 0
    total_rides = 0
    total_unmet = 0
    total_requests = 0
    total_drivers = 0
    total_gmv = 0
    total_utilization = 0

    prev_requests = 100
    prev_drivers = 80  # for driver lag

    for hour in range(24):

        # Context
        is_event, weather_rain = generate_context(hour)

        # Raw demand/supply
        raw_requests, raw_drivers = simulate_hour(hour, is_event, weather_rain)

        # Demand smoothing
        num_requests = int(0.7 * prev_requests + 0.3 * raw_requests)
        prev_requests = num_requests

        # Zone
        zone_type = get_zone(hour)

        # API
        payload = {
            "day": 1,
            "hour": hour,
            "day_of_week": 2,
            "is_event": is_event,
            "num_requests": num_requests,
            "num_drivers": raw_drivers,
            "zone_type_city_center": 1 if zone_type == "city_center" else 0,
            "zone_type_remote": 1 if zone_type == "remote" else 0,
            "zone_type_residential": 1 if zone_type == "residential" else 0,
            "weather_rain": weather_rain
        }

        result = call_api(payload)
        surge = min(result.get("surge_multiplier", 1), 2.0)

        # -------------------------------
        # Strategy B → elasticity + stronger feedback
        # -------------------------------
        if strategy == "B":
            elasticity = get_elasticity(zone_type)
            demand_factor = max(0.5, 1 - elasticity * (surge - 1))
            num_requests = int(num_requests * demand_factor)

            driver_boost = 1 + 0.7 * (surge - 1)
        else:
            driver_boost = 1 + 0.5 * (surge - 1)

        # -------------------------------
        # Driver lag (common to both)
        # -------------------------------
        num_drivers = int(0.7 * prev_drivers + 0.3 * (raw_drivers * driver_boost))
        prev_drivers = num_drivers

        # -------------------------------
        # Matching
        # -------------------------------
        match_efficiency = random.uniform(0.85, 0.98)

        rides_completed = int(min(num_requests, num_drivers) * match_efficiency)
        unmet_requests = max(0, num_requests - rides_completed)

        # -------------------------------
        # Pricing
        # -------------------------------
        base_fare = get_base_fare(zone_type)
        distance_km = get_distance(zone_type)
        fare = base_fare * distance_km * surge

        gmv = rides_completed * fare
        platform_revenue = gmv * COMMISSION

        # -------------------------------
        # Aggregate metrics
        # -------------------------------
        total_revenue += platform_revenue
        total_rides += rides_completed
        total_unmet += unmet_requests
        total_requests += num_requests
        total_drivers += num_drivers
        total_gmv += gmv

        utilization = rides_completed / num_drivers if num_drivers else 0
        total_utilization += utilization

    # -------------------------------
    # Final metrics
    # -------------------------------
    avg_utilization = total_utilization / 24
    conversion = total_rides / total_requests if total_requests else 0
    unmet_rate = total_unmet / total_requests if total_requests else 0
    avg_fare = total_gmv / total_rides if total_rides else 0
    supply_demand_ratio = total_drivers / total_requests if total_requests else 0

    return {
        "revenue": total_revenue,
        "rides": total_rides,
        "unmet": total_unmet,
        "conversion": round(conversion, 3),
        "unmet_rate": round(unmet_rate, 3),
        "avg_fare": round(avg_fare, 2),
        "supply_demand_ratio": round(supply_demand_ratio, 3),
        "avg_util": round(avg_utilization, 3)
    }


if __name__ == "__main__":

    import statistics

    NUM_RUNS = 30

    A_results = []
    B_results = []

    for _ in range(NUM_RUNS):
        A_results.append(run_simulation("A"))
        B_results.append(run_simulation("B"))

    def average_results(results):
        return {
            "revenue": round(statistics.mean([r["revenue"] for r in results]), 2),
            "rides": int(statistics.mean([r["rides"] for r in results])),
            "unmet": int(statistics.mean([r["unmet"] for r in results])),
            "conversion": round(statistics.mean([r["conversion"] for r in results]), 3),
            "unmet_rate": round(statistics.mean([r["unmet_rate"] for r in results]), 3),
            "avg_fare": round(statistics.mean([r["avg_fare"] for r in results]), 2),
            "supply_demand_ratio": round(statistics.mean([r["supply_demand_ratio"] for r in results]), 3),
            "avg_util": round(statistics.mean([r["avg_util"] for r in results]), 3),
        }

    result_A = average_results(A_results)
    result_B = average_results(B_results)

    print(f"\n--- A/B TEST RESULTS (AVERAGED OVER {NUM_RUNS} RUNS) ---\n")
    print("Strategy A:", result_A)
    print("Strategy B:", result_B)