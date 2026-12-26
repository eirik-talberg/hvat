from unittest import mock
from unittest.mock import Mock, ANY

import pytest
from hvac import Client

from hvat.hcp_vault_secrets.client import HASHICORP_CLOUD_URL, API_VERSION
from hvat.initialization import init_and_push


class TestInitHCPVaultSecrets:

    @pytest.fixture
    def vault_client(self, vault_init_result_raw):
        client = Mock(spec=Client)
        client.sys.is_initialized.return_value = False
        client.sys.initialize.return_value = vault_init_result_raw
        return client

    @pytest.fixture
    def hc_cloud_url(self):
        return f"{HASHICORP_CLOUD_URL}/{API_VERSION}/organizations/123/projects/456/apps"

    @pytest.fixture
    def hc_cloud_app_url(self, hc_cloud_url):
        return f"{hc_cloud_url}/hvat_integration_test/kv"

    @pytest.fixture
    def post_headers(self):
        return {'Authorization': ANY,
                "Content-Type": "application/json"}

    @mock.patch("hvat.hcp_vault_secrets.client.requests.post")
    def test_should_create_app(self, mock_post, vault_client, config_hcp_vault_secrets, hc_cloud_url, post_headers):
        init_and_push(vault_client, config_hcp_vault_secrets)

        expected_payload = {'name': 'hvat_integration_test'}

        mock_post.assert_any_call(hc_cloud_url, json=expected_payload, headers=post_headers)

    @mock.patch("hvat.hcp_vault_secrets.client.requests.post")
    def test_should_upload_root_token(self, mock_post, vault_client, config_hcp_vault_secrets, hc_cloud_app_url,
                                      post_headers):
        init_and_push(vault_client, config_hcp_vault_secrets)

        expected_payload = {'name': 'root_token', "value": "this_is_the_root_token"}

        mock_post.assert_any_call(hc_cloud_app_url, json=expected_payload, headers=post_headers)

    @mock.patch("hvat.hcp_vault_secrets.client.requests.post")
    def test_should_upload_unseal_keys(self, mock_post, vault_client, config_hcp_vault_secrets, hc_cloud_app_url,
                                       post_headers):
        init_and_push(vault_client, config_hcp_vault_secrets)

        expected_payload_1 = {'name': 'unseal_key_1', "value": "unseal_key_1"}
        mock_post.assert_any_call(hc_cloud_app_url, json=expected_payload_1, headers=post_headers)

        expected_payload_2 = {'name': 'unseal_key_2', "value": "unseal_key_2"}
        mock_post.assert_any_call(hc_cloud_app_url, json=expected_payload_2, headers=post_headers)

        expected_payload_3 = {'name': 'unseal_key_3', "value": "unseal_key_3"}
        mock_post.assert_any_call(hc_cloud_app_url, json=expected_payload_3, headers=post_headers)
