from hvat.errors import ConfigError


def validate_config(config: dict):
    if config["type"] != "hcp_vault_secrets":
        raise ConfigError(f"Incorrect config passed to validation: {config['type']}")

    hcp_config = config["config"]

    if "app_name" not in hcp_config.keys():
        raise ConfigError("HCP Vault Secrets: Missing 'app_name' configuration key at init.destination.config")

    if "organisation_id" not in hcp_config.keys():
        raise ConfigError("HCP Vault Secrets: Missing 'organisation_id' configuration key at init.destination.config")

    if "project_id" not in hcp_config.keys():
        raise ConfigError("HCP Vault Secrets: Missing 'project_id' configuration key at init.destination.config")
