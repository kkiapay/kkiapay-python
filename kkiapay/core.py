import json
from collections import namedtuple

import requests

from .exceptions import KkiapayException


def _to_transaction(d):
    # rename=True: "state" holds data chosen by the integrator, its keys may not be valid names.
    return namedtuple("KkiapayTransaction", d.keys(), rename=True)(*d.values())


class Kkiapay:

    BASE_URL = "https://api.kkiapay.me"
    SANDBOX_URL = "https://api-sandbox.kkiapay.me"

    def __init__(self, public_key, private_key, secret, sandbox=False, timeout=30):
        self.secret = secret
        self.sandbox = sandbox
        self.timeout = timeout
        self.public_key = public_key
        self.private_key = private_key
        self.headers = {
            "Accept": "application/json",
            "X-SECRET-KEY": self.secret,
            "X-API-KEY": self.public_key,
            "X-PRIVATE-KEY": self.private_key,
        }
        self.url = self.SANDBOX_URL if self.sandbox else self.BASE_URL
        self.transaction_url = self.url + "/api/v1/transactions/status"
        self.revert_url = self.url + "/api/v1/transactions/revert"
        self.payout_url = self.url + "/merchant/payouts/schedule"

    def verify_transaction(self, transaction_id):
        """Return the transaction, or raise KkiapayException if its status is unknown.

        Before delivering, check status == "SUCCESS", the amount, that the transaction
        belongs to your order, and that it has not already been used.
        """
        r = self._post(self.transaction_url, data={"transactionId": transaction_id})
        if r.status_code >= 500:
            raise KkiapayException("kkiapay API error (HTTP %s)" % r.status_code)
        try:
            return json.loads(r.text, object_hook=_to_transaction)
        except ValueError as e:
            raise KkiapayException(
                "Unexpected kkiapay response (HTTP %s)" % r.status_code
            ) from e

    def refund_transaction(self, transaction_id):
        return self._post(self.revert_url, data={"transactionId": transaction_id}).text

    def setup_payout(self, options):
        return self._post(self.payout_url, json=options).text

    def _post(self, url, **kwargs):
        try:
            return requests.post(
                url, headers=self.headers, timeout=self.timeout, **kwargs
            )
        except requests.RequestException as e:
            raise KkiapayException("kkiapay API unreachable: %s" % e) from e
