import os
import pandas as pd


def load_and_validate_data(file_path: str) -> pd.DataFrame:
    """
    Load raw placement CSV data and validate that all essential columns exist.
    
    Args:
        file_path (str): Relative or absolute path to the raw CSV file.

    Returns:
        pd.DataFrame: Loaded and schema-validated DataFrame.

    Raises:
        FileNotFoundError: If the file_path does not exist.
        ValueError: If essential required columns are missing from the dataset schema.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Critical Error: Targeted data footprint not discovered at {file_path}"
        )

    print(f"Executing secure data extraction from: {file_path}")

    df = pd.read_csv(file_path)

    # Standardize column names if raw dataset uses variant headers
    column_mapping = {
        "coding_skill_score": "coding_skills",
        "communication_skill_score": "communication_skills",
        "internships_count": "internships",
    }
    for old_col, new_col in column_mapping.items():
        if old_col in df.columns and new_col not in df.columns:
            df = df.rename(columns={old_col: new_col})

    required_columns = [
        "branch",
        "college_tier",
        "cgpa",
        "backlogs",
        "coding_skills",
        "communication_skills",
        "internships",
        "projects_count",
        "placement_status",
        "salary_package_lpa"
    ]

    missing_cols = [
        col
        for col in required_columns
        if col not in df.columns
    ]

    if missing_cols:
        raise ValueError(
            f"Schema Validation Failure: Missing essential feature targets: "
            f"{missing_cols}"
        )

    print(
        f"Data ingestion resolved successfully. "
        f"Dimensions captured: {df.shape[0]} samples, "
        f"{df.shape[1]} metrics."
    )

    return df


if __name__ == "__main__":

    DATA_PATH = os.path.join(
        "src",
        "data",
        "raw_placement_data.csv"
    )

    try:
        raw_data = load_and_validate_data(DATA_PATH)

    except Exception as e:
        print(
            f"Ingestion lifecycle termination: {str(e)}"
        )