#80 % clear 20%rain.. it wont rain all the time
#events like concert wont happen everyday so probability say 5%
import random
def generate_context_data(df):
    weather_list=[]
    event_list=[]
    for _ in range(len(df)):
        weather="rain" if random.random()<0.2 else "clear"
        is_event=1 if random.random()<0.05 else 0
        
        weather_list.append(weather)
        event_list.append(is_event)
    
    df["weather"]=weather_list
    df["is_event"]=event_list
    
    return df