from dal.cosmos_client import read_from_cosmos, delete_from_cosmos
from dal.blob_client import write_to_blob, read_from_blob

def get_billing_record(record_id):
    record = read_from_cosmos(record_id)
    if record:
        return record
    return read_from_blob(record_id)

def archive_old_billing_records(days_old):
    old_records = read_from_cosmos(filter_by_age=days_old)
    for record in old_records:
        record_id = record["id"]
        if write_to_blob(record_id, record):
            delete_from_cosmos(record_id)

            
# This function retrieves a billing record by its ID from Cosmos DB or Blob Storage.
# If the record is found in Cosmos DB, it returns that record.