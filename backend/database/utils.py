from datetime import UTC, datetime

import ulid


def utcnow() -> datetime:
    return datetime.now(UTC)


def new_ulid() -> str:
    return str(ulid.new())
