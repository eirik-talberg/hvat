import contextlib
import io
from unittest.mock import Mock

import pytest
from hvac import Client

from hvat.initialization import init_and_push


class TestInitStdout:

    @pytest.fixture
    def vault_client(self, vault_init_result_raw):
        client = Mock(spec=Client)
        client.sys.is_initialized.return_value = False
        client.sys.initialize.return_value = vault_init_result_raw
        return client

    def test_should_write_root_token_to_console(self, vault_client, config_stdout):
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            init_and_push(vault_client, config_stdout)

        assert "this_is_the_root_token" in f.getvalue()

    def test_should_write_unseal_keys_to_console(self, vault_client, config_stdout):
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            init_and_push(vault_client, config_stdout)

        assert "unseal_key_1" in f.getvalue()
        assert "unseal_key_2" in f.getvalue()
        assert "unseal_key_3" in f.getvalue()
