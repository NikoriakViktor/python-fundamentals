"""dispatch: the dispatch office "Smachno + Taxi", a package of data structures."""

from dispatch.models import Order
from dispatch.service import Dispatcher

__all__ = ["Dispatcher", "Order"]
