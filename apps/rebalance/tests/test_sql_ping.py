import os
import pytest
from tigerx_rebalance.bridge.sql import ping

@pytest.mark.skipif(
    not all(os.getenv(k) for k in ["SQL_SERVER","SQL_DB"]),
    reason="SQL env not configured"
)
def test_sql_ping():
    assert ping() is True
