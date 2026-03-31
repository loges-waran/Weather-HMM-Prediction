import pandas as pd

def load_data():
    data = pd.read_csv("dataset.csv")
    weather_map = {"Sunny":0, "Cloudy":1, "Rainy":2}
    data["Weather"] = data["Weather"].map(weather_map)
    return data["Weather"].values