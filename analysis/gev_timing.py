"""Timing of the closed-form generalized-eigenvector (GEV) secrecy beamformer
at N_t = 64, used as the classical reference in Section 9.3.

Run: python analysis/gev_timing.py
Reports the median and 95th-percentile solve time over 200 Rayleigh draws
(seed 1, SNR 10 dB) with SciPy's dense Hermitian generalized eigensolver
(scipy.linalg.eigh, largest eigenpair only). The timer covers the solve only;
building the two matrices is excluded. The script also prints the CPU,
library versions and BLAS thread count, so the result can be compared across
machines. The reference run is stored in results/gev_timing_output.txt.
"""
import os
import platform
import time

import numpy as np
import scipy.linalg as sl

N_T, SNR, DRAWS = 64, 10.0, 200
rng = np.random.default_rng(1)
times = []
for _ in range(DRAWS):
    hb = (rng.normal(size=N_T) + 1j * rng.normal(size=N_T)) / np.sqrt(2)
    he = (rng.normal(size=N_T) + 1j * rng.normal(size=N_T)) / np.sqrt(2)
    a = np.eye(N_T) + SNR * np.outer(hb, hb.conj())
    b = np.eye(N_T) + SNR * np.outer(he, he.conj())
    t0 = time.perf_counter()
    sl.eigh(a, b, subset_by_index=[N_T - 1, N_T - 1])
    times.append(time.perf_counter() - t0)
def cpu_name():
    try:
        with open("/proc/cpuinfo") as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


try:
    from threadpoolctl import threadpool_info
    threads = ", ".join(f"{d['internal_api']}={d['num_threads']}" for d in threadpool_info())
except ImportError:
    threads = "threadpoolctl not installed"
print(f"CPU: {cpu_name()} ({os.cpu_count()} logical cores)")
print(f"Python {platform.python_version()}, NumPy {np.__version__}, SciPy {__import__('scipy').__version__}")
print(f"BLAS threads: {threads}")
print(f"N_t = {N_T}, draws = {DRAWS}, seed 1, solve only")
print(f"median {np.median(times) * 1e3:.3f} ms, "
      f"95th percentile {np.percentile(times, 95) * 1e3:.3f} ms")
