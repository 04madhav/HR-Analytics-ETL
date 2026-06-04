
from sqlalchemy import create_engine

def load_data(df):

    engine = create_engine(
        "sqlite:///../database/hr_analytics.db"
    )

    df.to_sql(
        "employee_analytics",
        engine,
        if_exists="replace",
        index=False
    )

    print("Loaded Successfully")