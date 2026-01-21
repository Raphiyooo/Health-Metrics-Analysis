import pandas as pd

dataframe = pd.read_csv("./gym_members_exercise_tracking_synthetic_data.csv")

print(dataframe["Experience_Level"].sample(20))