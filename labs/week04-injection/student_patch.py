"""Student task: complete the two bounded injection defenses. Sandbox only."""

import ipaddress


def authenticate(connection, username: str, password: str):
    """Return the matching (id, username) row or None.

    Bind the two values as SQLite parameters. Do not format input into SQL.
    The supplied connection has a users(id, username, password) table.
    """
    cursor = connection.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    return cursor.fetchone()


def ping_argv(host: str) -> list[str]:
    """Return ['ping', '-c', '1', host] for a single IPv4 address.

    This bounded task accepts IPv4 addresses, including 127.0.0.1, only.
    Reject command separators, extra arguments, hostnames and invalid addresses
    with ValueError. The caller always uses shell=False.
    """
    if not isinstance(host, str) or host.strip() != host:
        raise ValueError("Invalid IPv4 address")
    try:
        ip = ipaddress.IPv4Address(host)
    except ValueError as exc:
        raise ValueError("Invalid IPv4 address") from exc

    return ["ping", "-c", "1", str(ip)]