class DeckValidationError(Exception):
    """Custom exception for deck validation errors.

    Attributes:
        message: Human-readable error description.
    """

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return self.message


class DeckModelValidationError(Exception):
    """Custom exception for DeckModel schema-level validations"""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return self.message


class NotFoundError(Exception):
    """Generic not-found exception for resources.

    Usage:
      - NotFoundError(resource="Card", id=123)
      - NotFoundError(resource="Deck", id=999)
    """

    def __init__(self, resource: str, id: int):
        res = resource.strip()
        final_message = f"{res} not found (id={id})"
        final_code = f"{res.lower().replace(' ', '_')}_not_found"
        super().__init__(final_message)
        self.message = final_message
        self.code = final_code

    def __str__(self) -> str:
        return self.message
