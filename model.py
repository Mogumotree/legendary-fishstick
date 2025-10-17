import numpy as np
import pickle

# Load the logistic regression model
with open('/home/piccaso/code /flaskdiscovery/logistic_regression_model.pkl', 'rb') as f:
    loaded_LogReg = pickle.load(f)


def predict_outcome_logistic(home_team_rank_change, away_team_rank_change, home_team_rank, away_team_rank, tournament_friendly, tournament_fifa_wc_qualification, tournament_other):
    # Preprocess input data
    features = np.array([[home_team_rank_change, away_team_rank_change, home_team_rank, away_team_rank, 
                          tournament_friendly, tournament_fifa_wc_qualification, tournament_other]])
    
    # Make prediction
    prediction = loaded_LogReg.predict(features)
    
    return prediction

# Example usage
home_team_rank_change = 7
away_team_rank_change = 1
home_team_rank = 70
away_team_rank = 159
tournament_friendly = 0
tournament_fifa_wc_qualification = 0
tournament_other = 1

prediction = predict_outcome_logistic(home_team_rank_change, away_team_rank_change, home_team_rank, away_team_rank, tournament_friendly, tournament_fifa_wc_qualification, tournament_other)


# Convert integer to string
num_str = str(prediction)

# Check the type of the converted variable
print(num_str)
import re
number = re.sub(r'[\[\]]', '',num_str)
print(number)  # Output: '2'

3