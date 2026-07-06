import pickle 
import numpy as np 
from sklearn.ensemble import RandomForestClassifier 
from sklearn.preprocessing import StandardScaler 
X = np.random.rand(100, 8) 
y = np.random.randint(0, 2, 100) 
scaler = StandardScaler() 
X_scaled = scaler.fit_transform(X) 
model = RandomForestClassifier() 
model.fit(X_scaled, y) 
with open("model.pkl", "wb") as f: pickle.dump(model, f) 
with open("scaler.pkl", "wb") as f: pickle.dump(scaler, f) 
print("Success!") 
