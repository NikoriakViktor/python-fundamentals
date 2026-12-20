"""Функції для пулу процесів у розділі «Multiprocessing».

Процес-працівник мусить мати змогу їх імпортувати, тому вони лежать у модулі,
а не в клітинках ноутбука.
"""
import time
import os
import random


def sum_bills(bills):
    """Виторг однієї зміни: сума всіх чеків."""
    return sum(bills)


def recount_district(x):
    """Нічний перерахунок району x: чим більший номер, тим більше поїздок рахувати."""
    result = sum(i * i for i in range(x * 100_000))
    return (x, result, os.getpid())


def price_routes(batch):
    """Ціни маршрутів на завтра для однієї пачки: тримає процесор, нічого не чекає."""
    return sum(i * i for i in range(1_500_000))


def resize_dish_photo(args):
    """Зменшує фото страви для меню: «перерахунок пікселів» і контрольна сума."""
    photo_id, size = args
    result = sum(i % 256 * i % 256 for i in range(size))
    return {"photo_id": photo_id, "checksum": result % 1_000_000, "worker_pid": os.getpid()}


def convert_grayscale(image_id):
    """Переводить фото страви у відтінки сірого для друкованого меню."""
    return sum(i * i for i in range(2_000_000))


def worker_task(x):
    return x ** 2


def count_orders_unsafe(shared, times):
    """Збільшує спільний лічильник замовлень без замка: прочитати, додати, записати."""
    for _ in range(times):
        shared.value += 1


def count_orders_safe(shared, times):
    """Те саме, але кожне збільшення — під замком самого Value."""
    for _ in range(times):
        with shared.get_lock():
            shared.value += 1
