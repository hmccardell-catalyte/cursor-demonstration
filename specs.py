from datetime import datetime, timedelta

STALE_DAYS = 90


def is_stale_bucket(last_accessed_date, days_stale=STALE_DAYS):
    """
    Returns True if the bucket has not been accessed in over `days_stale` days.
    """
    if not isinstance(last_accessed_date, datetime):
        raise TypeError("last_accessed_date must be a datetime object.")
    return (datetime.now() - last_accessed_date).days > days_stale


def get_recommended_action(department):
    """
    Returns the recommended action for a stale bucket according to business rules.
    """
    if department == "Marketing":
        return "Archive"
    elif department == "Finance":
        return "Compliance Review"
    else:
        return "Notify Owner"


def process_buckets(bucket_list):
    """
    Processes a list of buckets, annotating each with stale status and recommended action.
    Each bucket is a dict with at least 'name', 'department', and 'last_accessed' (datetime) fields.
    Returns a new list with additional fields: 'is_stale', 'action'
    """
    processed = []
    for bucket in bucket_list:
        stale = is_stale_bucket(bucket["last_accessed"])
        action = get_recommended_action(bucket["department"]) if stale else None
        processed.append({**bucket, "is_stale": stale, "action": action})
    return processed


# --- Test Data and Example Usage ---

test_buckets = [
    {
        "name": "marketing-bucket-01",
        "department": "Marketing",
        "last_accessed": datetime.now() - timedelta(days=120),
    },
    {
        "name": "finance-bucket-02",
        "department": "Finance",
        "last_accessed": datetime.now() - timedelta(days=91),
    },
    {
        "name": "eng-bucket-03",
        "department": "Engineering",
        "last_accessed": datetime.now() - timedelta(days=40),
    },
    {
        "name": "sales-bucket-04",
        "department": "Sales",
        "last_accessed": datetime.now() - timedelta(days=180),
    },
]

if __name__ == "__main__":
    processed = process_buckets(test_buckets)
    for bucket in processed:
        print(
            f"{bucket['name']} | Stale: {bucket['is_stale']} | Action: {bucket['action']}"
        )
