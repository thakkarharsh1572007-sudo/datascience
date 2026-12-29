import numpy as np
import pandas as pd
#  task 3

np.random.seed(42)

n_rows = 150

student_ids = [f"S{i:03d}" for i in range(1, n_rows + 1)]
batches = np.random.choice(["Morning", "Evening", "Weekend"], size=n_rows)
subjects = np.random.choice(["Maths", "Science", "English"], size=n_rows)
marks = np.round(np.random.normal(loc=62, scale=15, size=n_rows)).clip(0, 100).astype(int)
attendance_pct = np.random.randint(50, 101, size=n_rows)
fees_paid = np.random.choice(["Yes", "No"], size=n_rows, p=[0.8, 0.2])

df = pd.DataFrame({
    "student_id": student_ids,
    "batch": batches,
    "subject": subjects,
    "marks": marks,
    "attendance_pct": attendance_pct,
    "fees_paid": fees_paid,
})

df.to_csv("coaching_marks.csv", index=False)
print(f"Saved coaching_marks.csv with {len(df)} rows.")