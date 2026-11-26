import json
import numpy as np
import pandas as pd


class ThresholdModel:
    def __init__(self):
        self.threshold_ = None
        self.direction_ = None

    def fit(self, X, y):
        X = np.asarray(X).ravel()
        y = np.asarray(y).ravel()
        thresholds = np.linspace(X.min(), X.max(), 100)

        best_acc = -1.0
        for t in thresholds:
            for direction in ("<=", ">="):
                preds = (X <= t).astype(int) if direction == "<=" else (X >= t).astype(int)
                acc = np.mean(preds == y)
                if acc > best_acc:
                    best_acc = acc
                    self.threshold_ = float(t)
                    self.direction_ = direction
        return self

    def predict(self, X):
        X = np.asarray(X).ravel()
        if self.direction_ == "<=":
            return (X <= self.threshold_).astype(int)
        return (X >= self.threshold_).astype(int)


def load_data(filepath="fest_registrations.csv"):
    return pd.read_csv(filepath)


def preprocess(df, train_size=210):
    features = ["hostel_distance_km", "reg_days_before"]
    train_df = df.iloc[:train_size]
    test_df = df.iloc[train_size:]

    X_train = train_df[features]
    y_train = train_df["attended"].to_numpy()
    X_test = test_df[features]
    y_test = test_df["attended"].to_numpy()
    return X_train, y_train, X_test, y_test


def train(X_train, y_train):
    models = {}
    for col in X_train.columns:
        model = ThresholdModel()
        model.fit(X_train[col], y_train)
        models[col] = model
    return models


def evaluate(models, X_test, y_test):
    best_feature = None
    best_model = None
    best_accuracy = -1.0

    for col, model in models.items():
        preds = model.predict(X_test[col])
        acc = float(np.mean(preds == y_test))
        print(f"Feature '{col}' -> Test Accuracy: {acc:.2%}")
        if acc > best_accuracy:
            best_accuracy = acc
            best_feature = col
            best_model = model

    return best_feature, best_model, best_accuracy


def save_model(best_feature, best_model, accuracy, filepath="fest_model.json"):
    model_artifact = {
        "feature": best_feature,
        "threshold": best_model.threshold_,
        "direction": best_model.direction_,
        "test_accuracy": round(accuracy, 4),
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(model_artifact, f, indent=2)
    print(f"Saved best model to '{filepath}': {model_artifact}")


if __name__ == "__main__":
    df = load_data("fest_registrations.csv")
    X_train, y_train, X_test, y_test = preprocess(df)
    models = train(X_train, y_train)
    best_feature, best_model, best_acc = evaluate(models, X_test, y_test)
    save_model(best_feature, best_model, best_acc, "fest_model.json")