import os
import pandas as pd

ALLOWED_TABLES = {
    "company",
    "leadership",
    "products",
    "locations",
    "missing_data",
    "ai_summary"
}

# CSV folder location
DATA_FOLDER = os.path.join(
    os.path.dirname(__file__),
    "zoho_csv_data"
)


def get_table_data(table_name, limit=1000):

    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table is not allowed.")

    file_path = os.path.join(
        DATA_FOLDER,
        f"{table_name}.csv"
    )

    if not os.path.exists(file_path):
        return []

    df = pd.read_csv(file_path)

    df = df.head(limit)

    df = df.where(pd.notna(df), None)

    return df.to_dict(orient="records")


def get_database_snapshot():

    snapshot = {}

    for table in ALLOWED_TABLES:

        file_path = os.path.join(
            DATA_FOLDER,
            f"{table}.csv"
        )

        if os.path.exists(file_path):

            df = pd.read_csv(file_path)

            snapshot[table] = len(df)

        else:

            snapshot[table] = 0

    return snapshot
