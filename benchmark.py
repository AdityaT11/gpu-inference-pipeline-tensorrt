start = time.time()
for _ in range(200):
    gpu_session.run(None, {input_name: dummy_input})
end = time.time()

gpu_latency = (end - start) / 200

# -------- Results --------
print("\n===== Benchmark Results =====")
print(f"CPU Latency: {cpu_latency:.6f} sec")
print(f"GPU Latency: {gpu_latency:.6f} sec")

if gpu_latency > cpu_latency:
    print("\nInsight: GPU slower due to overhead for small model")
else:
    print("\nInsight: GPU faster for this workload")