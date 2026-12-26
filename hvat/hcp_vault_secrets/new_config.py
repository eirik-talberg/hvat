from dataclasses import dataclass


@dataclass
class HCPVaultSecretsConfig:
    app_name: str
    organisation_id: str
    project_id: str

    @dataclass
    class Auth:
        client_id: str
        client_secret: str

        @staticmethod
        def create(config):
            return HCPVaultSecretsConfig.Auth(**config)

    auth: Auth

    @staticmethod
    def create(config: dict):
        return HCPVaultSecretsConfig(**config)
