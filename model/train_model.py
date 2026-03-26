import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("../dataset/earthquake.csv")

data = data.dropna()

data['risk'] = data['mag'].apply(lambda x: 1 if x > 5 else 0)

X = data[['latitude', 'longitude', 'depth', 'mag']]
y = data['risk']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

joblib.dump(model, "earthquake_model.pkl")

print("Model trained!")