class ServiceError(Exception):
    """Raised by the service layer; converted into an HTTP response in main.py."""

    def __init__(self, message: str, status_code: int = 500):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
