import pandas as pd
import os

from sklearn.tree import DecisionTreeClassifier

# ====================================================== #
# GET CURRENT DIRECTORY
# ====================================================== #

current_dir = os.path.dirname(__file__)

dataset_path = os.path.join(
    current_dir,
    "dataset.csv"
)

# ====================================================== #
# LOAD DATASET
# ====================================================== #

dataset = pd.read_csv(
    dataset_path
)

# ====================================================== #
# FEATURES
# ====================================================== #

X = dataset[
    ["deadline", "importance"]
]

# ====================================================== #
# LABEL ENCODING
# ====================================================== #

priority_mapping = {
    "Low": 0,
    "Medium": 1,
    "High": 2
}

y = dataset["priority"].map(
    priority_mapping
)

# ====================================================== #
# TRAIN MODEL
# ====================================================== #

model = DecisionTreeClassifier()

model.fit(X, y)

# ====================================================== #
# REVERSE LABELS
# ====================================================== #

reverse_mapping = {
    0: "Low",
    1: "Medium",
    2: "High"
}

# ====================================================== #
# PREDICTION FUNCTION
# ====================================================== #

def predict_priority(
    deadline,
    importance
):

    prediction = model.predict([
        [deadline, importance]
    ])[0]

    return reverse_mapping[
        prediction
    ]