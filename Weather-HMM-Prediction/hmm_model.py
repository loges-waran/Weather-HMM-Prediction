import numpy as np
from hmmlearn.hmm import CategoricalHMM

def train_hmm(data):
    model = CategoricalHMM(n_components=3, n_iter=100)
    data = data.reshape(-1, 1)
    model.fit(data)
    return model

def predict_weather(model, days=5):
    X, Z = model.sample(days)
    return Z