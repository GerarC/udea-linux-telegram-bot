from common.domain.error.domain_error import DomainError


class DuelValidationError(DomainError):
    """Raised when /duelo is used with invalid players, points or duration."""

    def __init__(self, message: str) -> None:
        # NOTE: message is already user-facing Spanish copy explaining what's wrong.
        super().__init__(message, user_message=message)
