import time
import threading

def print_numbers():
    for i in range(1, 6):
        print(f"Number: {i}")
        time.sleep(3)  # Sleep for 3 seconds
        
def print_letters():
    for letter in "ABCDE":
        print(f"Letter: {letter}")
        time.sleep(3)  # Sleep for 3 seconds
        
# Create threads for each function
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start the threads
t1.start()
t2.start()