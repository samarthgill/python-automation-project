import pandas as pd

try:
    data = pd.read_csv("task 1/data.csv")
except FileNotFoundError:
    print("The file 'task_logs.csv' was not found.")
    exit()

data = data.dropna()
data = data[data["duration_min"] > 0]

data["start"] = pd.to_datetime(data["start"], errors="coerce")
data = data.dropna(subset=["start"])

user= data.groupby("user")["duration_min"].sum()

task = data.groupby("task_type")["duration_min"].sum()
top = task.sort_values(ascending=False).head(3)

print("\nTIME SPENT ")
print(user)
print("\n TIME SPENT ")
print(task)
print("\nTOP 3 TASK TYPES")
print(top)

user.to_csv("task 1/user.csv", header=["total_minutes"])
task.to_csv("task 1/task.csv", header=["total_minutes"])
