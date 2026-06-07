import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib

np.random.seed(42)

data = []

for _ in range(5000):

    cars = np.random.randint(0, 60)
    bikes = np.random.randint(0, 80)
    trucks = np.random.randint(0, 20)

    tod = np.random.randint(0, 4)
    rush = np.random.randint(0, 2)

    road_condition = 1
    lane_count = 1

    green_time = (
        15
        + cars * 1.2
        + bikes * 0.5
        + trucks * 4
        + rush * 15
    )

    green_time = min(max(green_time, 10), 270)

    data.append([
        cars,
        bikes,
        trucks,
        tod,
        rush,
        road_condition,
        lane_count,
        green_time
    ])

df = pd.DataFrame(
    data,
    columns=[
        "cars",
        "bikes",
        "trucks",
        "tod",
        "rush",
        "road_condition",
        "lane_count",
        "green_time"
    ]
)

X = df.drop("green_time", axis=1)
y = df["green_time"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "traffic_model.pkl"
)

print("Model created successfully")