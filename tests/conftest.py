import base64

import pytest


@pytest.fixture
def vault_init_result_raw():
    return {
        "root_token": "this_is_the_root_token",
        "keys": ["unseal_key_1", "unseal_key_2", "unseal_key_3"],
        "keys_base64": [
            base64.b64encode(b"unseal_key_1"),
            base64.b64encode(b"unseal_key_2"),
            base64.b64encode(b"unseal_key_3"),
        ],
    }


@pytest.fixture(scope="session")
def initialize_vault_result():
    return {
        "root_token": "this_is_the_root_token",
        "unseal_keys": {
            "1": "unseal_key_1",
            "2": "unseal_key_2",
            "3": "unseal_key_3"
        },
        "unseal_keys_encoded": {
            "1": f"{base64.b64encode(b'unseal_key_1')}",
            "2": f"{base64.b64encode(b'unseal_key_2')}",
            "3": f"{base64.b64encode(b'unseal_key_3')}"
        }
    }


@pytest.fixture(scope="session")
def config_hcp_vault_secrets():
    return {
        "vault_url": "http://localhost:8200",
        "init": {
            "auto_unseal": False,
            "destination": {
                "type": "hcp_vault_secrets",
                "config": {
                    "app_name": "hvat_integration_test",
                    "organisation_id": "123",
                    "project_id": "456",
                    "auth": {
                        "client_id": "abc123",
                        "client_secret": "abc123"
                    }
                }
            }
        }
    }


@pytest.fixture(scope="session")
def config_stdout():
    return {
        "vault_url": "http://localhost:8200",
        "init": {
            "auto_unseal": False,
            "destination": {
                "type": "stdout"
            }
        }
    }
