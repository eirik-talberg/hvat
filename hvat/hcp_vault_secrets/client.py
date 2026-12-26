from requests import HTTPError, post

from hvat.errors import ExternalServiceError, AuthenticationError

HASHICORP_CLOUD_URL = "https://api.cloud.hashicorp.com/secrets"
HASHICORP_AUTH_URL = "https://auth.hashicorp.com/oauth/token"
API_VERSION = "2023-06-13"
CONTENT_TYPE_JSON = "application/json"


class HCPVaultSecretsClient:
    auth_token = None

    def __init__(self, organisation_id: str, project_id: str, client_id: str, client_secret: str):
        self.organisation_id = organisation_id
        self.project_id = project_id
        self.client_id = client_id
        self.client_secret = client_secret

    def _fetch_auth_token(self):
        body = {
            "audience": "https://api.hashicorp.cloud",
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }
        response = post(HASHICORP_AUTH_URL, json=body)

        try:
            response.raise_for_status()
        except HTTPError as e:
            raise AuthenticationError(str(e))

        self.auth_token = response.json()["access_token"]

    def create_app(self, app_name: str):
        if self.auth_token is None:
            self._fetch_auth_token()

        url = f"{HASHICORP_CLOUD_URL}/{API_VERSION}/organizations/{self.organisation_id}/projects/{self.project_id}/apps"
        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": CONTENT_TYPE_JSON
        }
        body = {
            "name": app_name
        }

        response = post(url, json=body, headers=headers)
        try:
            response.raise_for_status()
        except HTTPError as e:
            raise ExternalServiceError(str(e))

    def create_app_secret(self, app_name: str, name: str, value: str):
        if self.auth_token is None:
            self._fetch_auth_token()

        url = f"{HASHICORP_CLOUD_URL}/{API_VERSION}/organizations/{self.organisation_id}/projects/{self.project_id}/apps/{app_name}/kv"

        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": CONTENT_TYPE_JSON
        }
        body = {
            "name": name,
            "value": value
        }

        response = post(url, json=body, headers=headers)
        try:
            response.raise_for_status()
        except HTTPError as e:
            raise ExternalServiceError(str(e))
