"""
utils.py contains generic utility function that can be copy-pasted to any project.
"""
import logging
from time import time


# noinspection PyUnresolvedReferences
class Timer:
    """
    Utility context manager used to measure code performance.
    If critical time is > 0 and the code tooks longer then it performs a error log.
    """

    def __init__(self, name, *, logger=None, critical_time=0):
        self.name = name
        self.critical_time = critical_time
        self.logger = logger
        self.then = None

    def __enter__(self):
        if self.logger is None:
            self.logger = logging.getLogger("Timer")
        self.then = time()

    def __exit__(self, *a, **kwa):
        delta = time() - self.then
        total = round(delta * 1000, 2)
        self.logger.debug(f"[Timer] {self.name} took {total} ms")
        if 0 < self.critical_time <= total:
            self.logger.error(f"{self.name} has took too long! {total}ms.")
