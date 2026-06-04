import pandas as pd

def extract_data():

    employee_df = pd.read_csv(
        "../data/employee_data.csv"
    )

    engagement_df = pd.read_csv(
        "../data/employee_engagement_survey_data.csv"
    )

    training_df = pd.read_csv(
        "../data/training_and_development_data.csv"
    )

    attendance_df = pd.read_csv(
        "../data/attendance.csv"
    )

    return (
        employee_df,
        engagement_df,
        training_df,
        attendance_df
    )