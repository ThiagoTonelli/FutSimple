import time as _time

class Retry:

    def __init__(self, retries=3, delay=1):
        self.retries = retries
        self.delay = delay

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < self.retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= self.retries:
                        raise e
                    _time.sleep(self.delay)
        return wrapper
        