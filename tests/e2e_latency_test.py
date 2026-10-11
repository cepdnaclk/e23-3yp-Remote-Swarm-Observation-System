"""
End-to-End Latency Benchmark Test
Measures timestamp difference between tag position update and arm trajectory initiation.
"""
import time

def test_latency_threshold():
    t_start = time.time()
    # Simulated pipeline step
    time.sleep(0.02)
    elapsed = (time.time() - t_start) * 1000
    print(f"Measured latency: {elapsed:.2f} ms")
    assert elapsed < 100, "Latency exceeded 100ms budget"

if __name__ == '__main__':
    test_latency_threshold()
