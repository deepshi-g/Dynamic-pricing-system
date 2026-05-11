import random

def generate_supply(df):
    
    driver_list = []
    
    for _, row in df.iterrows():
        
        hour = row["hour"]
        zone = row["zone_type"]
        weather = row["weather"]
        
        # Base supply
        if 8 <= hour <= 10 or 18 <= hour <= 21:
            drivers = random.randint(60, 100)#peak hours so many drivers will come online as incentive comes
        elif 0 <= hour <= 5:
            drivers = random.randint(20, 50)#night time only few ppl come online
        else:
            drivers = random.randint(40, 80) #else moderate ppl will come online
        
        # Zone effect
        if zone == "city_center":  #zone is city centre , many drivers will come
            drivers += 20
        elif zone == "airport":
            drivers += 10
        elif zone == "remote":
            drivers -= 20
        
        # Weather effect
        if weather == "rain": #when it rains, the drivers wont prefer to come
            drivers -= 20
        
        driver_list.append(max(drivers, 1))  # avoid zero
    
    df["num_drivers"] = driver_list
    
    return df

