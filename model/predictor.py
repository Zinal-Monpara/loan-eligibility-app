
import joblib

def load_model():
    return joblib.load("model/loan_model.pkl")

def predict(model, input_data):
    return model.predict(input_data)[0]
