from dal.billing_dal import get_billing_record
from unittest.mock import patch

@patch("dal.billing_dal.read_from_cosmos")
@patch("dal.billing_dal.read_from_blob")
def test_get_billing_record_from_cosmos(mock_blob, mock_cosmos):
    # Mocking Cosmos DB returns a valid record
    mock_cosmos.return_value = {"id": "123", "amount": 100}
    mock_blob.return_value = None  # Should not be used

    result = get_billing_record("123")
    
    assert result == {"id": "123", "amount": 100}
    mock_cosmos.assert_called_once_with("123")
    mock_blob.assert_not_called()

@patch("dal.billing_dal.read_from_cosmos")
@patch("dal.billing_dal.read_from_blob")
def test_get_billing_record_from_blob(mock_blob, mock_cosmos):
    # Cosmos DB returns nothing, Blob returns the record
    mock_cosmos.return_value = None
    mock_blob.return_value = {"id": "123", "archived": True}

    result = get_billing_record("123")
    
    assert result == {"id": "123", "archived": True}
    mock_cosmos.assert_called_once_with("123")
    mock_blob.assert_called_once_with("123")

@patch("dal.billing_dal.read_from_cosmos")
@patch("dal.billing_dal.read_from_blob")
def test_get_billing_record_not_found(mock_blob, mock_cosmos):
    # Both Cosmos DB and Blob return nothing
    mock_cosmos.return_value = None
    mock_blob.return_value = None

    result = get_billing_record("unknown-id")
    
    assert result is None


    # The actual content of the result is not checked here, as it depends on the
    # implementation of the data access layer and the test environment setup.