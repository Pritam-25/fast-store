import jwt
from fastapi import Request, Security, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from shared.config import env
from shared.exception import AppException

# In production, load this from os.getenv("SECRET_KEY")
SECRET_KEY = env.SECRET_KEY
ALGORITHM = "HS256"

security = HTTPBearer(auto_error=False)


def verify_token(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Security(security),
):
    """Validates the JWT and returns the payload (user info)"""
    try:
        token = None

        if credentials is not None:
            token = credentials.credentials

        if not token:
            token = request.cookies.get("access_token")

        if not token:
            raise AppException(
                message="Not authenticated",
                status_code=status.HTTP_401_UNAUTHORIZED,
            )

        # Decode the token using our shared secret
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload

    except jwt.ExpiredSignatureError:
        raise AppException(
            message="Token has expired",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    except jwt.InvalidTokenError:
        raise AppException(
            message="Invalid token",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
