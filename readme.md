# kkiapay-python

- [Introduction](#introduction)
- [Installation](#installation)
- [Usage](#usage)
- [Road map](#road-map)
- [Contributing](#contributing)
- [License](#license)

## Introduction

Community-driven admin KkiaPay Sdk for Python.

## Installation

To get the latest version of Laravel `kkiapay-python`, simply run:

```bash
pip install kkiapay
```

## Usage

Behold, the power of `kkiapay-python`:

```python
from kkiapay import Kkiapay

k = Kkiapay('public_key', 'private_key', 'secret', sandbox=True)

transaction = k.verify_transaction('LVFNrK1nx')

print(transaction)
# => KkiapayTransaction(
#       performed_at='2019-07-11T11:24:42.687Z',
#       type='DEBIT',
#       status='FAILED',
#       source='MOBILE_MONEY',
#       amount=1,
#       fees=0,
#       country='BJ',
#       reason='invalid_number',
#       transactionId='LVFNrK1nx',
#       performedAt='07/11/2019'
#   )

print(transaction.status)
# => FAILED
print(transaction.amount)
# => 1
```

## Road map

`kkiapay-python` is still under heavy development, we decided to ship it in this early stage so you can help us make it better.

Here's the plan for what's coming:

- [x] Sandbox and Live environments
- [x] Verify Transaction
- [ ] Refund Transaction
- [ ] Schedule Payout
- [ ] Add better errors and exceptions
- [ ] Add tests.

## Contributing

Check our [contribution guide](CONTRIBUTING.md).

## License

`kkiapay-python` is open-sourced software licensed under the [MIT license](https://opensource.org/licenses/MIT).

## Before you deliver an order

Always verify the transaction from your server, never from the browser or the app, and check that:

1. `status` is `SUCCESS`;
2. `amount` covers the amount of the order;
3. `state` (the `data` given to the widget) refers to this very order;
4. the `transactionId` has never been used for another order.

If the API cannot be reached, the outcome is unknown: keep the order pending and try again later.
