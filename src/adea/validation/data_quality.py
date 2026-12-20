# Data quality validation module for ADEA

import pandas as pd

# Check for missing values in the DataFrame
def check_missing_values(dataframe: pd.DataFrame) -> dict:
    missing_values = dataframe.isnull().sum()
    missing_report = missing_values[missing_values > 0].to_dict()

    return missing_report

# Check for duplicate records in the DataFrame
def check_duplicates(dataframe: pd.DataFrame) -> int:
    duplicate_count = dataframe.duplicated().sum()

    return int(duplicate_count)

# Check for required columns in the DataFrame
def check_required_columns(dataframe: pd.DataFrame, required_columns: list) -> list:
    missing_columns = [ 
        column for column in required_columns if column not in dataframe.columns
    ]

    return missing_columns

# Check for negative values in a specific column
def check_negative_amounts(dataframe: pd.DataFrame, column: str) -> int:
    if column not in dataframe.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    negative_count = (dataframe[column] < 0).sum()

    return int(negative_count)

# Generate a comprehensive quality report
def generate_quality_report(dataframe: pd.DataFrame) -> dict:

    report = {
        "total_records": len(dataframe),
        "total_columns": len(dataframe.columns),
        "missing_values": check_missing_values(dataframe),
        "duplicate_records": check_duplicates(dataframe),
        "missing_columns": check_required_columns(
            dataframe,
            [
                "order_id",
                "customer_id",
                "order_amount",
                "order_status"
            ]
        ),
        "negative_amounts": check_negative_amounts(
            dataframe,
            "order_amount"
        )
    }

    return report