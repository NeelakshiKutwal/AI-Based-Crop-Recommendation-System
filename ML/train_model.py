import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier 
import joblib

data = pd.read_csv("../Dataset/crop_recommendation.csv")

# Step 2: Separate features and label
X = data[['N', 'P', 'K', 'ph', 'temperature', 'humidity', 'rainfall']]
y = data['label']

# Step 3: Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Create the ML model :
model = RandomForestClassifier()

# Step 5: Train the model :
model.fit(X_train, y_train)

# Step 6: Save the trained model :
joblib.dump(model, "crop_model.pkl")

print("Model trained successfully and saved as crop_model.pkl")