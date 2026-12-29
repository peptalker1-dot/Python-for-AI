#BoundedSemaphore
#Unlike a regular semaphore, BoundedSemaphore detects releases that would increase its counter beyond its original value.
import threading

semaphore = threading.BoundedSemaphore(2)

with semaphore:
    print("Resource acquired")