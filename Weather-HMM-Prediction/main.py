from data_loader import load_data
from hmm_model import train_hmm, predict_weather

weather_states = ["Sunny", "Cloudy", "Rainy"]

data = load_data()

model = train_hmm(data)

prediction = predict_weather(model, 5)

print("Predicted Weather:")
for day, state in enumerate(prediction):
    print(f"Day {day+1}: {weather_states[state]}")