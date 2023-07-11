import threading
import time

# Function to be executed in a separate thread
def print_numbers():
    for i in range(1, 6):
        print(f"Thread 1: {i}")
        time.sleep(1)

# Function to be executed in another separate thread
def print_letters():
    for letter in 'ABCDE':
        print(f"Thread 2: {letter}")
        time.sleep(1)

# Create two thread objects
thread1 = threading.Thread(target=print_numbers)
thread2 = threading.Thread(target=print_letters)

# Start the threads
thread1.start()
thread2.start()

# Wait for the threads to finish
thread1.join()
thread2.join()

print("Threads execution completed.")


"""
In Python, threading refers to the ability to run multiple threads (smaller units of a program) concurrently within a single process. 
Each thread represents an independent flow of execution, allowing for concurrent execution of different parts of a program.

Threading is used to achieve parallelism and can be particularly useful when dealing with tasks that involve I/O operations or 
when you want to perform multiple tasks simultaneously.

In the above example, we create two threads using the Thread class from the threading module. Each thread is assigned a target function 
to execute (print_numbers and print_letters in this case). The start() method is called on each thread to start their execution. 
The join() method is used to wait for the threads to finish before proceeding with the main thread's execution.

When you run this code, you will see that the numbers and letters are printed concurrently by the two threads.

Threading allows for concurrent execution, but it's important to note that Python's Global Interpreter Lock (GIL) prevents true parallel 
execution of threads. This means that even though multiple threads are created, they are still executed in a sequential manner due to the 
GIL. For CPU-bound tasks, consider using the multiprocessing module instead, which allows for true parallel execution using separate processes.
"""
