import pandas as pd

class LoadRecommender:
    def __init__(self, data_path="data/cleaned_consumption.csv"):
        self.df = pd.read_csv(data_path)

    def recommend(self, state):
        subset = self.df[self.df["State"] == state]
        avg_consumption = subset["Consumption_MU"].mean()
        avg_kWh_per_day = avg_consumption * 1e6
        avg_kW_continuous = avg_kWh_per_day / 24
        voltage = 230
        current = round(avg_kW_continuous * 1000 / voltage, 2)
        return {"State": state, "Average kW Load": round(avg_kW_continuous,2), 
                "Recommended Voltage": voltage, "Estimated Current (A)": current}
