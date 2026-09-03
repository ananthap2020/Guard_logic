import time
import threading

def print_numbers():
    for i in range(1,6):
        print(f"Number: {i}")
        time.sleep(1)
        
def print_letters():
    for letter in "ABCDE":
        print(f"Letter: {letter}")
        time.sleep(1)
        
t1 = threading.Thread(target = print_numbers)
t2 = threading.Thread(target = print_letters)

t1.start()
t1.join()

t2.start()
t2.join()

print("All tasks are completed!")
