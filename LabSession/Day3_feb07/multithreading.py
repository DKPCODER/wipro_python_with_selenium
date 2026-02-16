import threading
# basic threading
def task():
    print("Task running")

t1 = threading.Thread(target=task)
t1.start()
t1.join()

print("Main finished")

# multiple thread

import threading
import time

def task(name):
    for i in range(3):
        print(name, i)
        time.sleep(1)

t1 = threading.Thread(target=task, args=("A",))
t2 = threading.Thread(target=task, args=("B",))

t1.start()
t2.start()

t1.join()
t2.join()

#race_condition
import threading

count = 0
lock = threading.Lock()

def increment():
    global count
    with lock:
        for _ in range(100000):
            count += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)
