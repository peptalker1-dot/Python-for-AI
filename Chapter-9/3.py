#Barrier
#A Barrier makes multiple threads wait until all participating threads reach the same point.
import threading

barrier = threading.Barrier(3)


def worker(number):

    print("Worker ready:", number)

    barrier.wait()

    print("Worker proceeding:", number)


threads = []

for i in range(3):

    t = threading.Thread(target=worker, args=(i,))

    threads.append(t)
    t.start()


for t in threads:
    t.join()