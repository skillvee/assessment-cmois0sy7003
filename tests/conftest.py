import pytest
import pandas as pd

@pytest.fixture
def mock_invalid_sales_data():
    return pd.DataFrame([
        {"id": 1, "net_sales": -500, "discount": 0.1, "date": "2023-01-01"},
        {"id": 2, "net_sales": 1200, "discount": 1.5, "date": "2025-01-01"}
    ])

@pytest.fixture
def mock_sql_server_metadata():
    return {"tables": ["[User Orders]", "[Product Catalog]"], "schema": "dbo"}