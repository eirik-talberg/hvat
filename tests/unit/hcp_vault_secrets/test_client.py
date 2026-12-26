from unittest import mock
from unittest.mock import call, Mock

import pytest

from hvat.hcp_vault_secrets.client import HCPVaultSecretsClient, ExternalServiceError, AuthenticationError


@mock.patch("hvat.hcp_vault_secrets.client.post", side_effect=[
    Mock(json=lambda: {"access_token": "mock_access_token"}),
    Mock()
])
class TestCreateApp:

    @pytest.fixture
    def client(self):
        return HCPVaultSecretsClient("org_id", "project_id", "client_id", "client_secret")

    def error(self):
        raise ExternalServiceError("Some error")

    def test_should_fetch_auth_token_if_not_present_in_client(self, mock_post, client):
        client.create_app("app_name")
        expected_calls = [
            call(
                "https://auth.hashicorp.com/oauth/token",
                json={
                    "audience": "https://api.hashicorp.cloud",
                    "grant_type": "client_credentials",
                    "client_id": "client_id",
                    "client_secret": "client_secret"
                }
            ),
            call(
                "https://api.cloud.hashicorp.com/secrets/2023-06-13/organizations/org_id/projects/project_id/apps",
                json={"name": "app_name"},
                headers={
                    "Authorization": "Bearer mock_access_token",
                    "Content-Type": "application/json"
                }
            )
        ]

        mock_post.assert_has_calls(expected_calls)

    def test_should_post_to_hcp_vault_secrets(self, mock_post, client):
        client.auth_token = "mock_access_token"
        client.create_app("app_name")

        expected_calls = [
            call(
                "https://api.cloud.hashicorp.com/secrets/2023-06-13/organizations/org_id/projects/project_id/apps",
                json={"name": "app_name"},
                headers={
                    "Authorization": "Bearer mock_access_token",
                    "Content-Type": "application/json"
                }
            )
        ]

        mock_post.assert_has_calls(expected_calls)

    def test_should_raise_external_service_error_when_post_fails(self, mock_post, client):
        mock_post.side_effect = [
            Mock(json=lambda: {"access_token": "mock_access_token"}),
            Mock(raise_for_status=self.error)
        ]

        with pytest.raises(ExternalServiceError, match="Some error") as e:
            client.create_app("app_name")


@pytest.fixture
def hcp_vault_secrets_client(mocker):
    client = HCPVaultSecretsClient("org_id", "project_id", "client_id", "client_secret")
    mocker.patch.object(client, '_fetch_auth_token', return_value=None)
    return client


class TestHCPVaultSecretsClientCreateApp:
    def test_create_app(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            mocker.Mock(json=lambda: {"access_token": "mock_access_token"}),
            mocker.Mock(),
        ])

        hcp_vault_secrets_client.create_app("my_app")

        expected_calls = [
            call(
                "https://auth.hashicorp.com/oauth/token",
                json={
                    "audience": "https://api.hashicorp.cloud",
                    "grant_type": "client_credentials",
                    "client_id": "client_id",
                    "client_secret": "client_secret"
                }
            ),
            call(
                "https://api.cloud.hashicorp.com/secrets/2023-06-13/organizations/org_id/projects/project_id/apps",
                json={"name": "my_app"},
                headers={
                    "Authorization": "Bearer mock_access_token",
                    "Content-Type": "application/json"
                }
            )
        ]

        assert mocker.mock_calls == expected_calls

    def test_auth_failure(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            AuthenticationError("Authentication failed"),
            mocker.Mock(),
        ])

        with pytest.raises(AuthenticationError, match="Authentication failed"):
            hcp_vault_secrets_client.create_app("my_app")

    def test_create_app_failure(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            ExternalServiceError("App creation failed"),
        ])

        with pytest.raises(ExternalServiceError, match="App creation failed"):
            hcp_vault_secrets_client.create_app("my_app")


class TestHCPVaultSecretsClientCreateAppSecret:
    def test_create_app_secret(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            mocker.Mock(json=lambda: {"access_token": "mock_access_token"}),
            mocker.Mock(),
        ])

        hcp_vault_secrets_client.create_app_secret("my_app", "secret_name", "secret_value")

        expected_calls = [
            call(
                "https://auth.hashicorp.com/oauth/token",
                json={
                    "audience": "https://api.hashicorp.cloud",
                    "grant_type": "client_credentials",
                    "client_id": "client_id",
                    "client_secret": "client_secret"
                }
            ),
            call(
                "https://api.cloud.hashicorp.com/secrets/2023-06-13/organizations/org_id/projects/project_id/apps/my_app/kv",
                json={"name": "secret_name", "value": "secret_value"},
                headers={
                    "Authorization": "Bearer mock_access_token",
                    "Content-Type": "application/json"
                }
            )
        ]

        assert mocker.mock_calls == expected_calls

    def test_create_app_secret_failure(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            ExternalServiceError("App secret creation failed"),
        ])

        with pytest.raises(ExternalServiceError, match="App secret creation failed"):
            hcp_vault_secrets_client.create_app_secret("my_app", "secret_name", "secret_value")


class TestHCPVaultSecretsClientTokenCaching:
    def test_token_caching(self, mocker, hcp_vault_secrets_client):
        mocker.patch('hvat.hcp_vault_secrets.client.post', side_effect=[
            mocker.Mock(json=lambda: {"access_token": "mock_access_token"}),
            mocker.Mock(),
        ])

        hcp_vault_secrets_client.create_app("my_app")
        hcp_vault_secrets_client.create_app_secret("my_app", "secret_name", "secret_value")

        # Ensure that _fetch_auth_token is called only once
        assert hcp_vault_secrets_client._fetch_auth_token.call_count == 1
