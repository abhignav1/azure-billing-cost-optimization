import azure.functions as func
import json
from dal.billing_dal import get_billing_record

def main(req: func.HttpRequest, id: str) -> func.HttpResponse:
    record = get_billing_record(id)
    if record:
        return func.HttpResponse(json.dumps(record), status_code=200, mimetype="application/json")
    return func.HttpResponse("Record not found", status_code=404)