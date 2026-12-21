"""Student task: authenticate tokens and authorize each object. Sandbox only."""
import jwt


def decode_identity(token: str, secret: str, audience: str) -> str:
    """Return the authenticated subject or raise jwt.InvalidTokenError.

    Use PyJWT verification with HS256 as the only allowed algorithm, the supplied
    secret/audience, and required sub, exp and aud claims. Do not read claims with
    signature verification disabled. Never accept an unsigned token.
    """
    claims = jwt.decode(
        token,
        secret,
        algorithms=["HS256"],
        audience=audience,
        options={"require": ["sub", "exp", "aud"]},
    )
    subject = claims.get("sub")
    if not isinstance(subject, str) or not subject.strip():
        raise jwt.InvalidTokenError("subject is required")
    return subject


def owns_order(user: str, order: dict) -> bool:
    """Return True only when the authenticated user owns this order."""
    owner = order.get("owner") if isinstance(order, dict) else None
    return isinstance(owner, str) and bool(user) and owner == user
