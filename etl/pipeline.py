from extract import extract_data
from transform import transform_data
from load import load_data

print("Extracting...")

employee_df, engagement_df, training_df, attendance_df = extract_data()

print("Employee:", employee_df.shape)
print("Engagement:", engagement_df.shape)
print("Training:", training_df.shape)
print("Attendance:", attendance_df.shape)

print("Transforming...")

final_df = transform_data(
    employee_df,
    engagement_df,
    training_df
)

print(final_df.head())
print(final_df.shape)

print("Loading...")

load_data(final_df)

print("Completed")