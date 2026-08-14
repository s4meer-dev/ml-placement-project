import os
import pytest
import pandas as pd
from src.data.ingest import load_and_validate_data


def test_load_and_validate_data_success():
    """Test successful data loading and schema validation on raw placement data."""
    data_path = os.path.join("src", "data", "raw_placement_data.csv")
    df = load_and_validate_data(data_path)
    
    assert isinstance(df, pd.DataFrame)
    assert df.shape[0] > 0
    assert df.shape[1] >= 10
    
    required_cols = [
        "branch", "college_tier", "cgpa", "backlogs",
        "coding_skills", "communication_skills", "internships",
        "projects_count", "placement_status", "salary_package_lpa"
    ]
    for col in required_cols:
        assert col in df.columns


def test_load_and_validate_data_missing_file():
    """Test FileNotFoundError when targeted dataset does not exist."""
    missing_path = os.path.join("src", "data", "non_existent_dataset.csv")
    with pytest.raises(FileNotFoundError) as exc_info:
        load_and_validate_data(missing_path)
    
    assert "Critical Error: Targeted data footprint not discovered" in str(exc_info.value)


def test_load_and_validate_data_invalid_schema(tmp_path):
    """Test ValueError when essential schema columns are missing."""
    invalid_csv = tmp_path / "invalid_placement.csv"
    df_invalid = pd.DataFrame({"branch": ["CSE"], "cgpa": [8.5]})
    df_invalid.to_csv(invalid_csv, index=False)
    
    with pytest.raises(ValueError) as exc_info:
        load_and_validate_data(str(invalid_csv))
        
    assert "Schema Validation Failure" in str(exc_info.value)
