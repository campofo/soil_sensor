import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix,classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import cloudpickle
from config import ML_CONFIG

# Load synthetic data
df = pd.read_csv(ML_CONFIG["TRAINING_DATA"])

# Filter only 'Viable' data (we want to predict which plant will grow)
df = df[df['Viability'] == 'Viable']

# Encode target
le = LabelEncoder()
df['PlantEncoded'] = le.fit_transform(df['Plant'])

X = df[ML_CONFIG["FEATURES"]]
y = df['PlantEncoded']

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)
print(classification_report(y_test, y_pred))

# Save model and label encoder
with open(ML_CONFIG["MODEL_FILES"]["PREDICTOR"], "wb") as f:
    cloudpickle.dump(model, f)
with open(ML_CONFIG["MODEL_FILES"]["LABEL_ENCODER"], "wb") as f:
    cloudpickle.dump(le, f)
