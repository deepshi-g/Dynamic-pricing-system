from src.simulation.time_generator import generate_time_data
from src.simulation.context_generator import generate_context_data
from src.simulation.demand_generator import assign_zone, generate_demand
from src.simulation.supply_generator import generate_supply
from src.simulation.pricing import calculate_surge

df = generate_time_data(90) #for 90 days
df = generate_context_data(df)

df = assign_zone(df)
df = generate_demand(df)
df=generate_supply(df)
df=calculate_surge(df)

print(df.head())
print(df.shape)
print(df.describe())
df.to_csv("data/simulated_ride_data.csv", index=False)
