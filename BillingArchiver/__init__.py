import azure.functions as func
from dal.billing_dal import archive_old_billing_records

def main(mytimer: func.TimerRequest) -> None:
    archive_old_billing_records(days_old=90)


# This function is triggered by a timer and archives billing records older than 90 days.
# It uses the `archive_old_billing_records` function from the `dal.billing_dal` module.
# The function does not return any value, as it is intended to run periodically without user interaction