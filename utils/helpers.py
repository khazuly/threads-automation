import time


def delay(seconds):
    print(f"  tunggu {seconds}s...")
    time.sleep(seconds)


def truncate(text, max_len=100):
    return text[:max_len] + "…" if len(text) > max_len else text
