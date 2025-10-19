from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

model = joblib.load('model/house_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        features = [float(x) for x in request.form.values()]
        features_array = np.array([features])
        prediction = model.predict(features_array)[0]
        output = round(prediction, 2)
    except Exception as e:
        output = f"Error: {str(e)}"
    
    return render_template('index.html', prediction_text=f"Predicted House Price: ${output}")

if __name__ == "__main__":
    app.run(debug=True)
