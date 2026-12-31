"""Close a shift and keep every table's outcome, including failed bills."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from queue import Queue
from threading import Thread


def split_bill(guests):
    return 600 / guests


def close_shift(tables, workers=3):
    receipts = Queue()
    report = {}
    stop = object()

    def record():
        while True:
            item = receipts.get()
            try:
                if item is stop:
                    return
                table, outcome = item
                report[table] = outcome
            finally:
                receipts.task_done()

    clerk = Thread(target=record, name="receipt-clerk")
    clerk.start()
    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            jobs = {pool.submit(split_bill, n): table for table, n in tables.items()}
            for job in as_completed(jobs):
                try:
                    share = job.result()
                except ZeroDivisionError:
                    share = "check guests"
                receipts.put((jobs[job], share))
    finally:
        receipts.put(stop)
        receipts.join()
        clerk.join()
    return report


if __name__ == "__main__":
    bills = close_shift({1: 5, 2: 0, 3: 2, 4: 0, 5: 10})
    for table in sorted(bills):
        print(table, bills[table])
