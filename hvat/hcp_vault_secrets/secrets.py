from hvat.hcp_vault_secrets.client import HCPVaultSecretsClient


def upload_to_hcp_vault_secrets(config: dict, result: dict):
    organisation_id = config["organisation_id"]
    project_id = config["project_id"]
    client_id = config["auth"]["client_id"]
    client_secret = config["auth"]["client_secret"]

    client = HCPVaultSecretsClient(organisation_id, project_id, client_id, client_secret)

    app_name = config["app_name"]
    client.create_app(app_name)
    client.create_app_secret(app_name, "root_token", result["root_token"])

    for idx, key in result["unseal_keys"].items():
        client.create_app_secret(app_name, f"unseal_key_{idx}", key)
