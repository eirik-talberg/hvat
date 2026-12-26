class InvalidStateError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class ConfigError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class AuthenticationError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class ExternalServiceError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)
