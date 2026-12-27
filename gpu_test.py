import torch
import time

size = 4000

a = torch.randn(size, size)
b = torch.randn(size, size)

# CPU computation
start = time.perf_counter()

c_cpu = a @ b

cpu_time = time.perf_counter() - start

# Transfer data to GPU
a_gpu = a.to("cuda")
b_gpu = b.to("cuda")

# GPU warm-up
_ = a_gpu @ b_gpu
torch.cuda.synchronize()

# GPU computation
start = time.perf_counter()

c_gpu = a_gpu @ b_gpu
torch.cuda.synchronize()

gpu_time = time.perf_counter() - start

# Results
print(f"CPU time: {cpu_time:.6f} seconds")
print(f"GPU time: {gpu_time:.6f} seconds")
print(f"GPU speedup: {cpu_time / gpu_time:.2f}x")
