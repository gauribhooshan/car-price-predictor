from flask import Flask, render_template, request
import pickle
import pandas as pd
import time

app = Flask(__name__)

model = pickle.load(open("LinearRegressionModel.pkl", "rb"))
car = pd.read_csv("cleaned car.to_csv")

@app.route('/')
def home():
    companies = sorted(car['company'].unique())
    car_models = sorted(car['name'].unique())
    years = sorted(car['year'].unique(), reverse=True)
    fuel_types = car['fuel_type'].unique()

    return render_template('index.html',
                           companies=companies,
                           car_models=car_models,
                           years=years,
                           fuel_types=fuel_types)


@app.route('/predict', methods=['POST'])
def predict():

    company = request.form.get('company')
    car_models = request.form.get('car_models')
    year = request.form.get('year')
    fuel_type = request.form.get('fuel_type')
    kms_model = request.form.get('kms_model')

    # ✅ VALIDATION (IMPORTANT)
    if not kms_model:
        return "KMs Driven is required"

    try:
        kms_model = int(kms_model)
        year = int(year)
    except:
        return "Invalid input"

    # Example prediction (adjust based on your model)
    input_data = pd.DataFrame(
        [[company, car_models, year, kms_model, fuel_type]],
        columns=['company', 'name', 'year', 'kms_driven', 'fuel_type']
    )

    print(input_data)  # debugging ke liye
    time.sleep(2)
    prediction = model.predict(input_data)[0]

    companies = sorted(car['company'].unique())
    car_models_list = sorted(car['name'].unique())
    years = sorted(car['year'].unique(), reverse=True)
    fuel_types = car['fuel_type'].unique()

    return render_template(
        'index.html',
        prediction_text=f"₹ {round(prediction, 2)}",
        companies=companies,
        car_models=car_models_list,
        years=years,
        fuel_types=fuel_types
    )


if __name__ == "__main__":
    app.run(debug=True)

