"""dispatch — диспетчерська «Смачно + Таксі»: пакет структур даних."""

from dispatch.models import Order
from dispatch.service import Dispatcher

__all__ = ["Dispatcher", "Order"]
