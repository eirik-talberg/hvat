from typing import Optional

from hvat.config import validate_init_config
from hvat.errors import ConfigError
from hvat.hcp_vault_secrets.new_config import HCPVaultSecretsConfig


@dataclass
class HvatConfig:
    vault_url: str

    @dataclass
    class InitConfig:
        auto_unseal: bool
        destination: Optional[HCPVaultSecretsConfig]
        key_shares: int = 3
        key_threshold: int = 2

        @staticmethod
        def create(config):

            return HvatConfig.InitConfig(**config)

        @staticmethod
        def __validate__(config):
            if "auto_unseal" not in config.keys():
                raise ConfigError(
                    "Missing 'auto_unseal' option in configuration file. Please specify"
                )

            if config["auto_unseal"] is True:
                return

    init: InitConfig

    @staticmethod
    def create(config):
        if "init" in config.keys():
            init = HvatConfig.InitConfig.create(config)
            validate_init_config(config["init"])
