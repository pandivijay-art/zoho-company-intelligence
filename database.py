import os
import pandas as pd

# Allowed database tables
ALLOWED_TABLES = {
    "company",
    "leadership",
    "products",
    "locations",
    "missing_data",
    "ai_summary"
}

# CSV folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(BASE_DIR, "zoho_csv_data")


def get_table_data(table_name, limit=1000):
    """
    Read table data from CSV files.
    Returns records as a list of dictionaries.
    """

    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table is not allowed.")

    file_path = os.path.join(
        DATA_FOLDER,
        f"{table_name}.csv"
    )

    if not os.path.exists(file_path):
        return []

    try:
        df = pd.read_csv(
            file_path,
            encoding="utf-8-sig"
        )

        df = df.head(limit)

        # Convert NaN values to None
        df = df.astype(object).where(pd.notna(df), None)

        return df.to_dict(orient="records")

    except Exception as error:
        print(f"Error reading {table_name}.csv: {error}")
        return []


def get_database_snapshot():
    """
    Return record counts for all CSV files.
    """

    snapshot = {}

    for table_name in ALLOWED_TABLES:

        file_path = os.path.join(
            DATA_FOLDER,
            f"{table_name}.csv"
        )

        if os.path.exists(file_path):

            try:
                df = pd.read_csv(
                    file_path,
                    encoding="utf-8-sig"
                )

                snapshot[table_name] = len(df)

            except Exception as error:
                print(f"Error reading {table_name}.csv: {error}")
                snapshot[table_name] = 0

        else:
            snapshot[table_name] = 0

    return snapshot
