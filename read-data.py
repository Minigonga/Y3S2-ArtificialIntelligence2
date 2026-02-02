import pandas as pd

df = pd.read_csv('dataSet/employee_promotion_updated.csv')

promoted_df = df[df['is_promoted'] == 1]

# Find the row with the lowest training_score
lowest_training_score = promoted_df.loc[promoted_df['avg_training_score'].idxmin()]

print(lowest_training_score)