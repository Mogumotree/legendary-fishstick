from flask import Flask, render_template, request, redirect, url_for
import numpy as np
import pickle

app = Flask(__name__)

with open('/home/piccaso/code /flaskdiscovery/logistic_regression_model.pkl', 'rb') as f:
    loaded_LogReg = pickle.load(f)

@app.route('/prediction/<value>')
def result(value):
    return render_template('results.html' , value)

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/')
def homepage():
    return render_template('soccermain.html')

@app.route('/', methods=['POST'])
def predictor():
    int_features = [int(x) for x in request.form.values()]
    features = [np.array(int_features)]
    
    # Make prediction
    prediction = loaded_LogReg.predict(features)
    prediction_str = str(prediction[0])  # Convert prediction to string
    import re
    number = re.sub(r'[\[\]]', '',prediction_str)
    
    return render_template('result.html', prediction_value=number)

@app.route('/fifarankings')
def rankings():
    return render_template('fifaranks.html')

@app.route('/fixtures')
def fixtures():
    return render_template('fixtures.html')

if __name__ == "__main__":
    app.run(debug=True)
