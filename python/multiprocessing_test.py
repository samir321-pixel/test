import multiprocessing


def worker(num):
    """A simple function to simulate some task"""
    result = num * num
    print(f"Worker: {result}")


if __name__ == '__main__':
    # Create a list of numbers
    numbers = [1, 2, 3, 4, 5]

    # Create a Pool of worker processes
    pool = multiprocessing.Pool()

    # Map the worker function to the list of numbers
    pool.map(worker, numbers)

    # Close the pool
    pool.close()

    # Wait for the worker processes to finish
    pool.join()

"""
Multiprocessing in Python refers to the ability of a program to utilize multiple processors or CPU cores to execute tasks concurrently. 
It allows for parallel execution of multiple processes, enabling efficient utilization of available hardware resources and improving 
overall performance.

In this example, the worker function is defined, which takes a number as input, performs some computation (squaring the number), 
and prints the result. The multiprocessing.Pool class is used to create a pool of worker processes. 
The map function is then used to apply the worker function to each number in the list concurrently.
The pool.close() method is called to prevent any more tasks from being submitted to the pool, and the pool.join() method is used to 
wait for all the worker processes to complete before proceeding.
When you run the above code, you should see the results printed by the worker processes, showcasing the parallel execution of tasks.
Note that multiprocessing can be beneficial when dealing with CPU-bound tasks that can be parallelized. It may not always be useful for 
I/O-bound tasks, as the GIL (Global Interpreter Lock) in CPython restricts true parallel execution of multiple threads. 
In such cases, you might consider using asynchronous programming techniques like asyncio or threading for concurrent I/O operations.
"""


"""

In Python, thread and multiprocessing are two different approaches to achieve concurrent execution of code. They have some key differences in how they handle parallelism and share resources.

Threads:

Threads are lightweight execution units within a single process.
Threads share the same memory space and can access and modify shared data.
Threads are managed by the operating system's thread scheduler.
Multiple threads within a process can execute concurrently, but they may not run in parallel on multiple CPU cores.
Global Interpreter Lock (GIL) in CPython allows only one thread to execute Python bytecode at a time, which limits the parallelism of CPU-bound tasks.
Threads are suitable for I/O-bound tasks where waiting for input/output does not heavily rely on CPU processing.
Multiprocessing:

Multiprocessing involves running multiple processes in parallel, where each process has its own memory space.
Processes do not share memory by default and must use inter-process communication (IPC) mechanisms such as pipes, queues, or shared memory to exchange data.
Each process runs independently and can utilize multiple CPU cores, enabling true parallel execution.
GIL does not limit the parallelism of CPU-bound tasks in multiprocessing.
Multiprocessing is suitable for CPU-bound tasks that can benefit from utilizing multiple cores.
In summary, threads are lighter and more suitable for I/O-bound tasks, while multiprocessing provides true parallelism and is preferable for CPU-bound tasks. The choice between threads and multiprocessing depends on the specific requirements of your application and the nature of the workload you need to process.
"""