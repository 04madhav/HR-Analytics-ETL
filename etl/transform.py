import pandas as pd

def transform_data(
    employee_df,
    engagement_df,
    training_df
):

    employee_df = employee_df.drop_duplicates()

    employee_df = employee_df[
        [
            "EmpID",
            "FirstName",
            "LastName",
            "DepartmentType",
            "Division",
            "EmployeeStatus",
            "Performance Score",
            "Current Employee Rating"
        ]
    ]

    engagement_avg = (
        engagement_df
        .groupby("Employee ID")
        [
            [
                "Engagement Score",
                "Satisfaction Score",
                "Work-Life Balance Score"
            ]
        ]
        .mean()
        .reset_index()
    )

    training_summary = (
        training_df
        .groupby("Employee ID")
        .agg({
            "Training Cost":"sum",
            "Training Duration(Days)":"sum"
        })
        .reset_index()
    )

    hr_df = employee_df.merge(
        engagement_avg,
        left_on="EmpID",
        right_on="Employee ID",
        how="left"
    )

    hr_df = hr_df.merge(
        training_summary,
        left_on="EmpID",
        right_on="Employee ID",
        how="left"
    )

    return hr_df