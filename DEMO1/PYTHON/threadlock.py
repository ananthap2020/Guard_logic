import threading



lock = threading.Lock()



def task(name):

    with lock:

        print(name, "entered")

        print(name, "is working")

        print(name, "finished")



t1 = threading.Thread(target=task, args=("Thread 1",))

t2 = threading.Thread(target=task, args=("Thread 2",))



t1.start()

t2.start()



t1.join()

t2.join()