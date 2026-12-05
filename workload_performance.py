import time

sizes = [1000000, 5000000, 10000000, 20000000]

print("Workload Performance Test")
print("-" * 40)

for n in sizes:
    start = time.perf_counter()

    total = 0
    for i in range(n):
        total += i

    end = time.perf_counter()

    execution_time = end - start

    print(f"Workload Size: {n:,}")
    print(f"Execution Time: {execution_time:.4f} seconds")
    print("-" * 40)
