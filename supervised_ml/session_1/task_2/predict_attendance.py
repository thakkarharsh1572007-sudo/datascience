import json


def predict_student(student, model_data):
    feature_val = student[model_data["feature"]]
    threshold = model_data["threshold"]
    direction = model_data["direction"]

    if direction == "<=":
        return int(feature_val <= threshold)
    return int(feature_val >= threshold)


def main():
    with open("fest_model.json", "r", encoding="utf-8") as f:
        model_data = json.load(f)

    students = [
        {"hostel_distance_km": 2, "reg_days_before": 3},
        {"hostel_distance_km": 7, "reg_days_before": 10},
        {"hostel_distance_km": 12, "reg_days_before": 25},
    ]

    print(
        f"Loaded model -> feature: '{model_data['feature']}', "
        f"rule: {model_data['direction']} {model_data['threshold']:.2f}\n"
    )

    for s in students:
        pred = predict_student(s, model_data)
        status = "Will Attend (1)" if pred == 1 else "Will Not Attend (0)"
        print(
            f"Student ({s['hostel_distance_km']} km, {s['reg_days_before']} days) "
            f"-> {status}"
        )


if __name__ == "__main__":
    main()