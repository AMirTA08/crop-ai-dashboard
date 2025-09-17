from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load models
crop_model = joblib.load('crop_recommendation_model.pkl')
crop_le = joblib.load('label_encoder.pkl')
yield_model = joblib.load('crop_yield_model.pkl')

@app.route('/', methods=['GET', 'POST'])
def index():
    recommended_crop = None
    predicted_yield = None
    selected_option = 'recommendation'

    if request.method == 'POST':
        selected_option = request.form['option']

        if selected_option == 'recommendation':
            features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
            values = [float(request.form[f]) for f in features]
            input_df = pd.DataFrame([values], columns=features)
            pred_class = crop_model.predict(input_df)[0]
            recommended_crop = crop_le.inverse_transform([pred_class])[0]

        elif selected_option == 'yield':
            crop = request.form['crop']
            season = request.form['season']
            state = request.form['state']
            year = int(request.form['year'])
            area = float(request.form['area'])
            rainfall = float(request.form['rainfall'])
            fertilizer = float(request.form['fertilizer'])
            pesticide = float(request.form['pesticide'])
            production = float(request.form['production'])

            input_df = pd.DataFrame([{
                'Crop': crop,
                'Season': season,
                'State': state,
                'Year': year,
                'Area': area,
                'Annual_Rainfall': rainfall,
                'Fertilizer': fertilizer,
                'Pesticide': pesticide,
                'Production': production
            }])

            predicted_yield = yield_model.predict(input_df)[0]

    return render_template('index.html', crop=recommended_crop, yield_val=predicted_yield, option=selected_option)

if __name__ == '__main__':
    app.run(debug=True)
