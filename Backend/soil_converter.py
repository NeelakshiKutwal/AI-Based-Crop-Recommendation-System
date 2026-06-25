import pandas as pd
import random
soil_data = pd.read_csv("../Dataset/soil_nutrients_range.csv")

def getsoildata(soil_type):
    soil_parameter = soil_data["soil_type"]
    
    Found_soil = soil_parameter.str.lower() == soil_type.lower()
    if len(soil_data[Found_soil]) == 0:
        # Default values if soil not found
        return 50, 30, 40, 6.5
    
    Get_soil = soil_data[Found_soil]
    row = Get_soil.iloc[0]

    N_min = row["N_min"]
    N_max = row["N_max"]
    P_min = row["P_min"]
    P_max = row["P_max"]
    K_min = row["K_min"]
    K_max = row["K_max"]
    ph_min = row["ph_min"]
    ph_max = row["ph_max"]

    N = random.randint(N_min, N_max)
    P = random.randint(P_min, P_max)
    K = random.randint(K_min, K_max)
    ph =random.uniform(ph_min, ph_max)

    return N, P, K, ph


   



