#we will first create zones
#We simulate different areas:
#airport / city_center / residential / remote
#Not all zones are equally common:
#city_center → most frequent
#residential → common
#airport → less
#remote → rare
import random

def assign_zone(df):
    
    zones = ["city_center", "residential", "airport", "remote"]
    weights = [0.4, 0.3, 0.2, 0.1]
    
    df["zone_type"] = random.choices(zones, weights=weights, k=len(df))
    
    return df
#pick randomly but our population should be like 40%citycentre 30% residential like that, since its random it wont be exactly 40
#now demand part
def generate_demand(df):
    
    demand_list = []
    
    for _, row in df.iterrows():
        
        hour = row["hour"]
        zone = row["zone_type"]
        weather = row["weather"]
        is_event = row["is_event"]#taking all the inputs that might actually affect demand
        
        # Base demand
        if 8 <= hour <= 10 or 18 <= hour <= 21: #peak hours 8am to 10 am and 6pm to 9 as office hours= working ppl=prefer cab
            demand = random.randint(80, 120) #high demand, means fill with values between 80 and 120 random.. it shouldnt be 100 always right, thats artifical.. 100 means 100 rides demanded in that hour like that
        elif 12 <= hour <= 16:
            demand = random.randint(20, 50) #low demand, afternoon sun , ppl dont go out
        else:
            demand = random.randint(40, 80)
        
        # Zone effect
        if zone == "airport":
            demand += 30
        elif zone == "city_center":
            demand += 20
        elif zone == "remote":
            demand -= 10 #in remote areas ppl wont even use cab
            
            #why not residential? cuz its not fixed, it depends on time, in morning and eve office hours demand more, other times no, so this extra boost isnt added
        
        # Weather effect
        if weather == "rain":
            demand += 10
        
        # Event effect
        if is_event == 1:
            demand += 50
        
        demand_list.append(max(demand, 0))
    
    df["num_requests"] = demand_list
    
    return df