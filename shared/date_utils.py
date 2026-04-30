from datetime import datetime, timedelta

def is_older_than_days(timestamp, days):
    return timestamp < (datetime.utcnow() - timedelta(days=days))
