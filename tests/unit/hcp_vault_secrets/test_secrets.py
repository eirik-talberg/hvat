from unittest import mock
from unittest.mock import DEFAULT

import pytest

from hvat.hcp_vault_secrets.secrets import upload_to_hcp_vault_secrets


class TestUploadToHCPVaultSecrets:

    @pytest.fixture
    def app_name(self):
        return "hcp_vault_secrets_unittest"

    @pytest.fixture
    def config(self, app_name):
        return {
            "app_name": app_name,
            "organisation_id": "org123",
            "project_id": "proj123",
            "auth": {
                "client_id": "client_id_123",
                "client_secret": "client_secret_123"
            }
        }

    @pytest.fixture
    def mock_client(self):
        return mock.patch.multiple("hvat.hcp_vault_secrets.client.HCPVaultSecretsClient",
                                   create_app=DEFAULT,
                                   create_app_secret=DEFAULT)
    
    def test_shold_create_app_with_configued_app_name(self, config, initialize_vault_result, mock_client):
        with mock_client as mocks:
            upload_to_hcp_vault_secrets(config, initialize_vault_result)

        mocks["create_app"].assert_called_once()
        mocks["create_app"].assert_called_with(config["app_name"])

    def test_should_create_app_secret_with_root_token(self, config, initialize_vault_result, mock_client):
        with mock_client as mocks:
            upload_to_hcp_vault_secrets(config, initialize_vault_result)

        mocks["create_app_secret"].assert_any_call(config["app_name"], "root_token",
                                                   initialize_vault_result["root_token"])

    def test_should_create_app_secret_with_unseal_keys(self, config, initialize_vault_result, mock_client):
        with mock_client as mocks:
            upload_to_hcp_vault_secrets(config, initialize_vault_result)

        for idx, value in initialize_vault_result["unseal_keys"].items():
            mocks["create_app_secret"].assert_any_call(config["app_name"], f"unseal_key_{idx}",
                                                       value)
