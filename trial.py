from flask import Flask, render_template, request
import numpy as np
from joblib import load

app = Flask(__name__)

# Load the logistic regression model
model = load('logistic_regression_model.joblib')

# Route to display the form
@app.route('/', methods=['GET'])
def home():
    return render_template('trial.html.html')

# Route to handle form submission and make predictions
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # Get form data and convert to appropriate types
            home_team_rank_change = float(request.form['home_team_rank_change'])
            away_team_rank_change = float(request.form['away_team_rank_change'])
            home_team_rank = float(request.form['home_team_rank'])
            away_team_rank = float(request.form['away_team_rank'])
            tournament_friendly = float(request.form['tournament_friendly'])
            tournament_fifa_wc_qualification = float(request.form['tournament_fifa_wc_qualification'])
            tournament_other = float(request.form['tournament_other'])

            # Preprocess input data
            features = np.array([[home_team_rank_change, away_team_rank_change, home_team_rank, away_team_rank, 
                                tournament_friendly, tournament_fifa_wc_qualification, tournament_other]])

            # Make prediction
            prediction = model.predict(features)
            return render_template('result.html', prediction_text="The prediction is {}".format(prediction))
        except Exception as e:
            # Handle errors gracefully
            error_message = "An error occurred: {}".format(str(e))
            return render_template('error.html', error_message=error_message)

if __name__ == '__main__':
    app.run(debug=True)
