import pandas as pd
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Load dataset
data = pd.read_csv("../data/insurance_coverage_updated.csv")

X = data[['currentLimit', 'recommendedLimit', 'age', 'income']]
y = LabelEncoder().fit_transform(data['riskLevel'])

# ANN model
model = Sequential([
    Dense(32, activation='relu', input_shape=(4,)),
    Dense(16, activation='relu'),
    Dense(3, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(X, y, epochs=30, verbose=1)
model.save("../models/risk_prediction_model.h5")

print("✅ DL MODEL TRAINED USING insurance_coverage_updated.csv")
