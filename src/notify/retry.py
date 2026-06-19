import time

def retry_with_backoff(send, attempts=5):
    for n in range(attempts):
        try:
            return send()
        except Exception:
            if n == attempts-1:
                raise
            time.sleep(2**n)
