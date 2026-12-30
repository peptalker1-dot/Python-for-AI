#Thread-local storage
#Thread-local storage gives each thread its own independent value.
import threading

local_data = threading.local()


def worker(name):

    local_data.username = name

    print(
        threading.current_thread().name,
        local_data.username
    )


t1 = threading.Thread(target=worker, args=("Amit",))
t2 = threading.Thread(target=worker, args=("Rahul",))

t1.start()
t2.start()

t1.join()
t2.join()