#generate 
#hour=0--->23
#day_of_weel-->0-6
#first generate for 7 days and see , then we will increase

import pandas as pd
def generate_time_data(num_days=7):
    data=[]
    for day in range(num_days):
        for hour in range(24):
            row={
                "day" : day,
                "hour" : hour,
                "day_of_week" : day%7
            }
            data.append(row)
    df=pd.DataFrame(data)
    return df