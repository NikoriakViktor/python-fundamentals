"""Функції-працівники для лабораторної «Конвеєр обробки знімків під час повені».

Пул процесів запускає їх в окремих процесах, тому вони лежать у модулі,
який процес-працівник може імпортувати.
"""
import os
import time
import zlib

# Скільки разів «аналіз» проходить по растру. Це справжня робота процесора
# (а не time.sleep), тож потоки її не прискорять, а процеси — прискорять.
# На звичайному ноутбуці один тайл займає приблизно 0,1–0,3 с.
SAR_ROUNDS = 25_000


def _count_flood_pixels(raster_data, rounds):
    """Імітація аналізу радарного знімка: багато проходів по пікселях."""
    flood_px = 0
    for _ in range(rounds):
        flood_px = sum(1 for v in raster_data if v % 7 < 2)
    return flood_px


def mp_process_tile(tile_data):
    tile_id, region, raster_data = tile_data
    flood_px = _count_flood_pixels(raster_data, SAR_ROUNDS)
    return {
        "tile_id": tile_id,
        "region": region,
        "flood_pixels": flood_px,
        "worker_pid": os.getpid(),
    }


def worker_heavy_ipc(args):
    tile_id, huge_data = args
    time.sleep(0.05)
    return sum(huge_data[:10])


def worker_minimal_ipc(tile_id):
    time.sleep(0.05)
    return 45


def stage2_analyze(tile_info):
    raster = range(500)
    _count_flood_pixels(raster, SAR_ROUNDS)
    # crc32 дає однаковий результат у кожному процесі й запуску (на відміну від hash())
    flood_pct = zlib.crc32(tile_info["tile_id"].encode()) % 30
    return {
        "tile_id": tile_info["tile_id"],
        "flood_pct": flood_pct,
        "worker_pid": os.getpid(),
    }


def cpu_task(x):
    return sum(i * i for i in range(300_000))


def quick_task(tile_id):
    time.sleep(0.01)
    return f"done_{tile_id}"
