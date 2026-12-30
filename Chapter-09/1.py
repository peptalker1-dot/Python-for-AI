#Daemon threads
#Daemon threads do not keep the Python process alive when only daemon threads remain.
import threading
import time

def background_task():

    while True:
        print("Background working...")
        time.sleep(1)


t = threading.Thread(
    target=background_task,
    daemon=True
)

t.start()

time.sleep(3)

print("Main program exiting")