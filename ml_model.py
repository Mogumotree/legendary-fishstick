#Importing libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb
from pandas_profiling import ProfileReport
sb.set_style()
import warnings
warnings.filterwarnings("ignore")

# previewing top of fifa ranking data set
fifa_ranking = pd.read_csv('/home/piccaso/code /flaskdiscovery/fifa_ranking.csv')
#fifa_ranking.head()

# preview last five rows
#fifa_ranking.tail()

# previewing top of match results data set
match_results = pd.read_csv('/home/piccaso/code /flaskdiscovery/results.csv')
#match_results.head()

# preview last five rows
#match_results.tail()

# checking the shape of our datasets
#print(fifa_ranking.shape)

# checking the data types
#fifa_ranking.dtypes

#checking the data types
#match_results.dtypes

# checking for null values in the results dataset
#match_results.isna().sum()

# split date column into year, month, and day
md = match_results['date'].str.split('-',n=2, expand=True)
match_results['year'] = md[0]
match_results['month'] = md[1]
match_results['day'] = md[2]

#match_results = match_results.drop('date', 1)
match_results[['year', 'month', 'day']] = match_results[['year', 'month', 'day']].astype(int)
#match_results.dtypes
match_results.head()

# drop columns not needed
match_results = match_results.drop(['city', 'country'], axis=1)

#match_results.head()

# adding a score difference and win/draw/lose column relative to the home team
match_results['score_difference'] = match_results['home_score'] - match_results['away_score']
conditions = [(match_results['score_difference'] > 0), (match_results['score_difference'] == 0), (match_results['score_difference'] < 0)]
values = [2, 1, 0]  #where 2 is win, 1 is draw, 0 is loss
match_results['outcome'] = np.select(conditions, values)
match_results.shape

#selecting matches that took place between January 2006 and June 2018
recent_results = match_results[match_results['date'] >= '2006-01-01']
recent_results = recent_results[recent_results['date'] <= '2018-06-07']
recent_results.dtypes
#print(match_results.columns)

match_results.isna().sum()


# checking for null values in the results dataset
fifa_ranking.isna().sum()

fifa_ranking.head()


# splitting date column to year, month, day
new = fifa_ranking['rank_date'].str.split('-',n=2, expand=True)
fifa_ranking['year_rank'] = new[0]
fifa_ranking['month_rank'] = new[1]
fifa_ranking['day_rank'] = new[2]

#fifa_ranking = fifa_ranking.drop('rank_date', 1)
#fifa_ranking.tail()

# selecting appropriate columns
select_ranking = fifa_ranking[['rank', 'rank_change', 'country_full', 'rank_date', 'year_rank', 'month_rank', 'day_rank']]
select_ranking.head()
select_ranking.dtypes


# renaming countries with different names in the two data sets
select_ranking = select_ranking.replace("Côte d'Ivoire", 'Ivory Coast')
select_ranking.head()

#selecting fifa team rankings between 2006 and 2018
recent_ranking = select_ranking[select_ranking['rank_date'] >= '2006-01-01']
recent_ranking.head()

#For consistency, we select team ranks that fall within the same review period.

#drop date columns
recent_rank = recent_ranking.drop(['rank_date'],axis=1)
recent_games = recent_results.drop(['date'],axis=1)
recent_rank.head()

recent_games.head()

#We drop the date columns since we already have the year, month and days.

# convert year, month, and day to integer for merging
convert_dict = {'year_rank': int,
                'month_rank': int, 
                'day_rank': int
               } 
 

 
recent_rank = recent_rank.astype(convert_dict) 
recent_rank.dtypes

recent_games.dtypes



# Now, you can perform the merge
recent_rank.dtypes

# Proceed with the rest of your code...


# merging tables using inner join for home team rank and rank change
combo1 = pd.merge(recent_games, recent_rank, how='inner', left_on=['home_team','year', 'month'], right_on=['country_full', 'year_rank', 'month_rank'])
combo1 = combo1.drop(['year_rank', 'month_rank', 'day_rank', 'country_full'],axis=1)
combo1.rename(columns={'rank':'home_team_rank'}, inplace=True)
combo1.rename(columns={'rank_change':'home_rank_change'}, inplace=True)
combo1.dtypes

combo1.head()

# merging tables using inner join for away team rank and rank change
combo2 = pd.merge(combo1, recent_rank, how='inner', left_on=['away_team','year', 'month'], right_on=['country_full', 'year_rank', 'month_rank'])
combo2 = combo2.drop(['year_rank', 'month_rank', 'day_rank', 'country_full'],axis=1)
combo2.rename(columns={'rank':'away_team_rank'}, inplace=True)
combo2.rename(columns={'rank_change':'away_rank_change'}, inplace=True)
combo2.head()

# reducing cardinality of tournament column
combo2.replace(to_replace=['African Cup of Nations', 'Lunar New Year Cup',
       'AFC Asian Cup qualification', 'Cyprus International Tournament',
       'Malta International Tournament', 'AFC Challenge Cup',
       'COSAFA Cup', 'Kirin Cup',
       'Merdeka Tournament',
       'CFU Caribbean Cup qualification',
       'African Cup of Nations qualification', 'Copa del Pacífico',
       'AFF Championship', 'ELF Cup', 'CECAFA Cup',
       'UAFA Cup qualification', "King's Cup", 'CFU Caribbean Cup',
       'Gulf Cup', 'UNCAF Cup', 'EAFF Championship', 'Copa América',
       'Gold Cup', 'WAFF Championship', 'Island Games', 'AFC Asian Cup',
       'Nehru Cup', 'South Pacific Games',
       'Amílcar Cabral Cup', 'AFC Challenge Cup qualification',
       'Baltic Cup', 'SAFF Cup',
       'African Nations Championship', 'VFF Cup', 'Confederations Cup',
       'Dragon Cup', 'ABCS Tournament', 'Nile Basin Tournament',
       'Nations Cup', 'Copa Paz del Chaco', 'Pacific Games',
       'Oceania Nations Cup qualification', 'Oceania Nations Cup',
       'UAFA Cup', 'OSN Cup', 'Windward Islands Tournament',
       'Gold Cup qualification', 'Copa América qualification',
       'Intercontinental Cup', 'UEFA Euro qualification', 'UEFA Euro'], value = 'Other competition', inplace=True)

combo2.head()

combo2.tournament.unique()


#cheking for duplicates
combo2.duplicated().sum()

# dropping duplictes  
combo2 = combo2.drop_duplicates()

#cheking for duplicates
combo2.duplicated().sum()

#checking for outliers
#sb.boxplot(x=combo2['score_difference'])
#plt.title('Goal Difference')
#plt.show()

#checking for outliers
#sb.boxplot(x=combo2['home_score'])
#plt.title('Home Team Score')
#plt.show()

#checking for outliers
#sb.boxplot(x=combo2['away_score'])
#plt.title('Away Team Score')
#plt.show()

#checking table statistics
combo2.describe()

# compute iqr score to remove outliers for age and household size
q1_diff, q3_diff = np.percentile(combo2['score_difference'], [25, 75])
iqr_diff = q3_diff - q1_diff

lower_diff = q1_diff - (1.5 * iqr_diff)
upper_diff = q3_diff + (1.5 * iqr_diff)
upper_diff, lower_diff

#removing outliers
print(combo2.shape, ': With outliers')

combo2 = combo2.drop(combo2[combo2['score_difference'] > 5].index)
combo2 = combo2.drop(combo2[combo2['score_difference'] < -5].index)
combo2 = combo2.drop(combo2[combo2['home_score'] > 5.5].index)
combo2 = combo2.drop(combo2[combo2['away_score'] > 5.5].index)

print(combo2.shape, ': No outliers')
combo2.head()

#checking for outliers
#sb.boxplot(x=combo2['score_difference'])
#plt.title('Goal Difference')
#plt.show()

#checking for outliers
#sb.boxplot(x=combo2['home_score'])
#plt.title('Home Team Score')
#plt.show()

#checking for outliers
#sb.boxplot(x=combo2['away_score'])
#plt.title('Away Team Score')
#plt.show()

# checking the count for tournament types
combo2.tournament.value_counts()

# encode categorical columns
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
rresults_dummies = pd.get_dummies(combo2.drop(['away_team', 'home_team'], axis=1), prefix_sep='_', drop_first=True)
rresults_dummies[['away_team', 'home_team']] = combo2[['away_team', 'home_team']]
rresults_dummies.head()

# previewing last five rows of table with dummies
#rresults_dummies.tail()

# creating a profile report for the combined data set

#profile = ProfileReport(combo2, title='FIFA Matches and World Rankings Report')


#profile.to_notebook_iframe()

# save profile repot as html file
#profile.to_file("FIFA Matches and World Rankings Report.html")

# Logistic regression
rresults_dummies['year'] = rresults_dummies['year'].astype(int)

rresults_dummies.dtypes

recent_ranking = select_ranking[select_ranking['rank_date'] > '2006-01-01']
training1 = rresults_dummies[rresults_dummies['year']< 2016]
training1 = training1.drop(['day'],axis=1)
training1.head()

# assign features and target
X = training1[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification','tournament_Other competition']]
y = training1['outcome']

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=10)

#tranform the data using standard scaler
from sklearn.preprocessing import StandardScaler
feature_scaler = StandardScaler()
X_train = feature_scaler.fit_transform(X_train)
X_test = feature_scaler.transform(X_test)

# Fitting our model
# 
from sklearn.linear_model import LogisticRegression

LogReg = LogisticRegression(C=1)
LogReg.fit(X_train, y_train)

# Using the model to make predictions
y_pred = LogReg.predict(X_test)



# Evaluating the model
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score

cm = confusion_matrix(y_test, y_pred)
print(cm)
print('Accuracy' , accuracy_score(y_test, y_pred))

# selecting matches played in 2016 and beyond
validation = rresults_dummies[rresults_dummies['year']>=2016]
validation = validation.drop(['month', 'day'],axis=1)
validation.head()

# assigning features and targets
X_wc = validation[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y_wc = validation['outcome']

# transforming the data
X_wc = feature_scaler.transform(X_wc)
wc_pred = LogReg.predict(X_wc)

# checking model accuracy
cm = confusion_matrix(y_wc, wc_pred)
print(cm)
print('Accuracy' + str(accuracy_score(y_wc, wc_pred)))

#Assigning the features amd targets
X = training1[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y = training1['outcome']

# Splitting the dataset into train and test
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=10)

# scale the features using standard scaler
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# import PCA
from sklearn.decomposition import PCA
# train using 6 principal components
pca = PCA(n_components=6)
X_train = pca.fit_transform(X_train)
X_test = pca.transform(X_test)

# import Random Forest Classifier for predictions
from sklearn.ensemble import RandomForestClassifier

classifier = RandomForestClassifier(max_depth=4, random_state=9)
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)

# check model accuracy
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score

cm = confusion_matrix(y_test, y_pred)
print(cm)
print('Accuracy' , accuracy_score(y_test, y_pred))

# Assigning features and targets
X_wc = validation[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y_wc = validation['outcome']

#Transforming the features
X_wc = sc.transform(X_wc)
X_wc = pca.transform(X_wc)

#making predictions
wc_pred = classifier.predict(X_wc)

# Checking model accuracy
cm = confusion_matrix(y_wc, wc_pred)
print(cm)
print('Accuracy' + str(accuracy_score(y_wc, wc_pred)))

#Assigning the features amd targets
X = training1[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y = training1['outcome']

# Splitting the dataset into train and test
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.10, random_state=10)

# scale the features using standard scale
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# import LDA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA

# train using 2 linear discriminants
lda = LDA(n_components=2)
X_train = lda.fit_transform(X_train, y_train)
X_test = lda.transform(X_test)

# import Random Forest Classifier for predictions
from sklearn.ensemble import RandomForestClassifier

classifier = RandomForestClassifier(max_depth=5, random_state=300)
classifier.fit(X_train, y_train)
y_pred = classifier.predict(X_test)

# check model accuracy
cm = confusion_matrix(y_test, y_pred)
print(cm)
print('Accuracy' + str(accuracy_score(y_test, y_pred)))

# assigning features and targets
X_wc = validation[['home_rank_change', 'away_rank_change', 'home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y_wc = validation['outcome']

X_wc = sc.transform(X_wc)
X_wc = lda.transform(X_wc)
wc_pred = classifier.predict(X_wc)

# checking model accuracy
cm = confusion_matrix(y_wc, wc_pred)
print(cm)
print('Accuracy' + str(accuracy_score(y_wc, wc_pred)))

# assining features and target
X = training1[['home_team_rank', 'away_team_rank', 'home_rank_change', 'away_rank_change','tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y = training1['home_score']

# Fit linear Regression to the data set for comaprison with polynomial regression
from sklearn.linear_model import LinearRegression

reg_line = LinearRegression()
reg_line.fit(X,y)

# check score
reg_line.score(X,y)

# Fit polynomial model
from sklearn.preprocessing import PolynomialFeatures
poly_reg = PolynomialFeatures(degree=1)
X_poly = poly_reg.fit_transform(X)

X_poly_train, X_poly_test, y_train, y_test = train_test_split(X_poly,y, test_size = 0.1, random_state=10)

pol_reg = LinearRegression()
model = pol_reg.fit(X_poly_train, y_train)
score = model.score(X_poly_test, y_test)

#check score
score

X = training1[['home_team_rank', 'away_team_rank', 'tournament_Friendly', 'tournament_FIFA World Cup qualification', 'tournament_Other competition']]
y = training1['away_score']

# Fit polynomial Regression to the dataset
from sklearn.linear_model import LinearRegression

reg_line = LinearRegression()
reg_line.fit(X,y)

reg_line.score(X,y)

# Fit polynomial model
from sklearn.preprocessing import PolynomialFeatures
poly_reg = PolynomialFeatures(degree=1)
X_poly = poly_reg.fit_transform(X)

X_poly_train, X_poly_test, y_train, y_test = train_test_split(X_poly,y, test_size = 0.15, random_state=300)

pol_reg = LinearRegression()
model = pol_reg.fit(X_poly_train, y_train)
score = model.score(X_poly_test, y_test)
score

# Checking model accuracy
cm = confusion_matrix(y_wc, wc_pred)
print(cm)
print('Accuracy' + str(accuracy_score(y_wc, wc_pred)))


combo2.plot(x='home_team_rank', y='score_difference', style='o')
plt.ylabel('Score difference')
plt.title('Home Team Rank vs Score Difference')
plt.show()

