"""A single Smachno shift. Amounts are whole hryvnias in this exercise."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Sale:
    order_id: int
    amount: int

    def __post_init__(self):
        if type(self.order_id) is not int or self.order_id <= 0:
            raise ValueError("Expected a positive order ID")
        if type(self.amount) is not int or self.amount < 0:
            raise ValueError("Expected a non-negative whole amount")


class Shift:
    def __init__(self):
        self._sales = {}

    def record(self, sale: Sale) -> bool:
        previous = self._sales.get(sale.order_id)
        if previous is None:
            self._sales[sale.order_id] = sale
            return True
        if previous != sale:
            raise ValueError(f"Conflicting order {sale.order_id}")
        return False

    def snapshot(self) -> tuple[Sale, ...]:
        return tuple(self._sales.values())


def revenue(sales):
    return sum(sale.amount for sale in sales)


def largest(sales):
    return max((sale.amount for sale in sales), default=None)


def mean_receipt(sales: tuple[Sale, ...]):
    return revenue(sales) / len(sales) if sales else None


if __name__ == "__main__":
    shift = Shift()
    for sale in (Sale(7, 100), Sale(8, 250), Sale(7, 100), Sale(9, 0)):
        shift.record(sale)
    receipts = shift.snapshot()
    print(len(receipts), revenue(receipts), largest(receipts), mean_receipt(receipts))
