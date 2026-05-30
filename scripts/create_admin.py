#!/usr/bin/env python3
"""Create an admin user from the command line.

Usage:
    uv run python scripts/create_admin.py admin@example.com password123
"""

import os
import sys

HELP = """Create an admin user in the database.

Usage:
    python -m scripts.create_admin <email> <password>
    make admin <email> <password>

Arguments:
    email      User's email address (must be unique)
    password   Plain-text password (hashed with Argon2id before storage)

The user is created with is_admin=True and is_active=True.
"""


async def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        print(HELP)
        sys.exit(1 if len(sys.argv) < 3 else 0)

    from pwdlib import PasswordHash

    from backend.apps.users.models import User
    from backend.database import db

    email = sys.argv[1]
    password = sys.argv[2]

    password_hash = PasswordHash.recommended()
    hashed = password_hash.hash(password)

    async with db.session_factory() as session:
        if await User.exists(session, email=email):
            print(f"Error: user with email '{email}' already exists")
            await session.close()
            os._exit(1)

        user = User(email=email, password=hashed, is_admin=True, is_active=True)
        session.add(user)
        await session.commit()
        print(f"Admin user created: {user.id} ({email})")
    os._exit(1)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
