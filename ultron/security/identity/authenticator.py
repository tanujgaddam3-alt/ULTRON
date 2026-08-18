from datetime import UTC, datetime
from uuid import uuid4

from pydantic import BaseModel, Field


class UserIdentity(BaseModel):
    """
    Represents an authenticated user.
    """

    id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    username: str

    authenticated: bool = False

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )



class AuthenticationEngine:
    """
    Verifies user identity.
    """


    def __init__(self):

        self.users = {}


    def register_user(
        self,
        username: str,
        secret_hash: str,
    ):

        self.users[username] = secret_hash


    def authenticate(
        self,
        username: str,
        secret_hash: str,
    ) -> UserIdentity:


        stored = self.users.get(
            username
        )


        if (
            stored
            and stored == secret_hash
        ):

            return UserIdentity(
                username=username,
                authenticated=True,
            )


        return UserIdentity(
            username=username,
            authenticated=False,
        )
