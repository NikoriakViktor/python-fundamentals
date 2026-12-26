from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    """An order: an immutable value record."""

    order_id: int
    address: str
    deadline: str | None = None   # "HH:MM": such strings compare like times

    def __str__(self):
        text = f"#{self.order_id} {self.address}"
        return f"{text} by {self.deadline}" if self.deadline else text
