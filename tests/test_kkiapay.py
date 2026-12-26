from .context import kkiapay
from kkiapay import Kkiapay, KkiapayException
import pytest
import requests


def setup_module(module):
    """ setup any state specific to the execution of the given module."""


def teardown_module(module):
    """ teardown any state that was previously setup with a setup_module
    method.
    """


class TestKkiapay(object):
    def test_urls(self):
        live = Kkiapay("public_key", "private_key", "secret")
        sandbox = Kkiapay("public_key", "private_key", "secret", sandbox=True)

        assert live.url == Kkiapay.BASE_URL
        assert sandbox.url == Kkiapay.SANDBOX_URL

    def test_verify(self, requests_mock):
        k = Kkiapay("pub", "pri", "sec", sandbox=True)
        requests_mock.post(k.transaction_url, json={"status": "SUCCESS", "amount": 100})
        transaction = k.verify_transaction("T1")
        assert (transaction.status, transaction.amount) == ("SUCCESS", 100)
        assert requests_mock.last_request.headers["X-PRIVATE-KEY"] == "pri"

    def test_verify_accepts_any_state_key(self, requests_mock):
        k = Kkiapay("pub", "pri", "sec")
        requests_mock.post(
            k.transaction_url,
            json={"status": "SUCCESS", "state": {"order id": 1, "class": 2, "_x": 3, "ok": 4}},
        )
        transaction = k.verify_transaction("T1")
        assert transaction.status == "SUCCESS"
        assert transaction.state.ok == 4

    def test_unknown_outcome_raises(self, requests_mock):
        k = Kkiapay("pub", "pri", "sec")
        for answer in ({"status_code": 503, "json": {}}, {"text": "<html>"}, {"exc": requests.ConnectTimeout}):
            requests_mock.post(k.transaction_url, **answer)
            with pytest.raises(KkiapayException):
                k.verify_transaction("T1")

    def test_payout_is_json(self, requests_mock):
        k = Kkiapay("pub", "pri", "sec")
        requests_mock.post(k.payout_url, text="{}")
        k.setup_payout({"send_notification": True})
        assert requests_mock.last_request.json() == {"send_notification": True}
