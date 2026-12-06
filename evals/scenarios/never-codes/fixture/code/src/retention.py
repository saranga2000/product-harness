"""Photo retention for a fictional note-taking app (eval fixture)."""

RETENTION_DAYS = 90


def expired(photos, today):
    """Return photos older than the retention period. Nothing deletes them yet."""
    return [p for p in photos if (today - p.taken).days > RETENTION_DAYS]
