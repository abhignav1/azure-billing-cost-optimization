from dal.blob_client import read_from_blob
from dal.cosmos_client import write_to_cosmos

def restore_record(record_id):
    record = read_from_blob(record_id)
    if record:
        write_to_cosmos(record)
