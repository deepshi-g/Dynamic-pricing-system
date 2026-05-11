
import random


def calculate_surge(df, alpha=0.5, max_surge=3.0):
    
    surge_list = []
    ratio_list = []
    
    for _, row in df.iterrows():
        
        demand = row["num_requests"]
        drivers = row["num_drivers"]
        
        # Step 1: demand-supply ratio
        ratio = demand / drivers
        ratio_list.append(ratio)
        
        # Step 2: base surge logic
        if ratio <= 1:
            surge = 1.0
        else:
            surge = 1 + alpha * (ratio - 1)
        
        # Step 3: add controlled noise (real-world simulation)
        noise = random.uniform(-0.1, 0.1)
        surge += noise
        
        # Step 4: clip surge within bounds
        surge = max(1.0, min(surge, max_surge))
        
        surge_list.append(round(surge, 2))
    
    # Add columns
    df["demand_supply_ratio"] = ratio_list
    df["surge_multiplier"] = surge_list
    
    return df


#Case 1:
#demand ≈ drivers
#👉 surge ≈ 1
#Case 2:
#demand >> drivers
#👉 surge increases
#Case 3:
#very high imbalance
#👉 capped at 3.0