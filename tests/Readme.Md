This test suite is designed to validate the logic of the get_billing_record() function without depending on real Azure resources like Cosmos DB or Blob Storage.

It uses mocking (unittest.mock.patch) to simulate responses from the data access layer.

Purpose of the Tests
The goal is to ensure get_billing_record() behaves correctly under different scenarios:

When the record exists in Cosmos DB and there is no need to check Blob Storage, the system should directly return the record from Cosmos.

If the record is not found in Cosmos DB but exists in Blob Storage, the system should fall back to Blob and return the record from there.

If the record is found in neither Cosmos DB nor Blob Storage, the system should return a “Record not found” response to the client.


Test Function Details
✅ 1. test_get_billing_record_from_cosmos()
Mocks Cosmos to return a valid record.

Blob is never called.

✅ Verifies that the function returns the Cosmos record directly.

 2. test_get_billing_record_from_blob()
Mocks Cosmos to return None (not found).

Blob returns a record.

✅ Verifies that the function falls back to Blob and returns that record.

✅ 3. test_get_billing_record_not_found()
Mocks both Cosmos and Blob to return nothing.

✅ Ensures the function returns None (record not found anywhere).

| Concept                                      | Explanation                                          |
| -------------------------------------------- | ---------------------------------------------------- |
| `@patch()`                                   | Replaces the actual Cosmos/Blob functions with mocks |
| `mock_cosmos.return_value`                   | Controls what the mock will return when called       |
| `mock_cosmos.assert_called_once_with("123")` | Verifies that the function was called as expected    |
| `assert result == { ... }`                   | Checks that the logic returns correct data           |

Why This Test Style Is Useful:  
Doesn't require actual Cosmos or Blob setup.

Fast, repeatable, and CI/CD friendly.

Tests your code's logic, not Azure SDK behavior.