This is a utility function that checks whether a given timestamp is older than a certain number of days from the current UTC time.(is_older_than_days())

What it does:

Parameters:
timestamp: A datetime object — the time you want to check.

days: An int — the number of days to compare against.

🔹 Logic:
Subtracts days from the current UTC time.

Compares it with the given timestamp.

If timestamp is earlier, it returns True (i.e., it is older than N days).

Otherwise, it returns False.

Purpose
This function is commonly used to:

Filter old records (e.g., in archive_old_billing_records()).

Determine whether a file or record should be archived or deleted.

Perform cleanup or retention policy logic.
