# House Price Prediction App

This is a **basic Linear Regression project** that predicts house prices using a carefully selected set of features. The dataset originally contains many features, but only the most practical and relevant ones are used to train the model, simulating the perspective of a real estate investor.

## Dataset

The dataset is taken from **Kaggle – USA Housing Dataset**. It contains multiple features related to housing and demographic data, but for this project, only 5 key features were selected to feed into the Linear Regression model.

## Features

The following features are used in the model:

1. **Area Income** – Average income of residents in the area.
2. **Area House Age** – Age of the house.
3. **Area Number of Rooms** – Total number of rooms in the house.
4. **Area Number of Bedrooms** – Total number of bedrooms in the house.
5. **Area Population** – Population of the area.

These features are chosen because they are practical indicators a real estate investor would consider before buying a property.

## How to Run Locally

1. **Download** the project ZIP file and extract it.
2. **Create a Python virtual environment** (recommended):

```bash
python -m venv venv
```

3. **Activate the virtual environment**:

* Windows CMD:

```bash
venv\Scripts\activate
```

* Linux / Mac:

```bash
source venv/bin/activate
```

4. **Install dependencies**:

```bash
pip install -r requirements.txt
```

5. **Run the Flask app**:

```bash
python app.py
```

6. **Open the app in a browser** at `http://127.0.0.1:5000/` and fill in the form to predict house prices.

> **Optional:** If you have your own dataset, you can feed it into the Jupyter notebook instead of using the pre-trained model.

## Dependencies

* Python 3.x
* scikit-learn
* joblib
* pandas
* numpy
* matplotlib
* Flask

All dependencies can be installed via:

```bash
pip install -r requirements.txt
```

## Project Structure

```
house_price_prediction/
│
├─ model/                  # Saved machine learning model
├─ templates/              # HTML templates
├─ app.py                  # Flask application
├─ requirements.txt        # Python dependencies
└─ README.md               # Project description
```

## Author

**Rhythm Chauhan**

This project is open source under the MIT License. See the LICENSE file for details.
