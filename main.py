"""Monte-Carlo BER simulation of BPSK, QPSK and 16-QAM (Gray coded) over AWGN, compared with theory."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import erfc

rng = np.random.default_rng(1)
N = 2_000_000
ebn0_db = np.arange(0, 10)

def awgn(shape, ebn0, es_over_eb, es):
    n0 = es / (es_over_eb * ebn0)
    return rng.normal(scale=np.sqrt(n0 / 2), size=shape)

def bpsk(ebn0):
    b = rng.integers(0, 2, N); x = 2.0 * b - 1
    return np.mean(((x + awgn(N, ebn0, 1, 1)) > 0) != b)

def qpsk(ebn0):  # two independent BPSK streams on I and Q, Es = 2Eb
    b = rng.integers(0, 2, (N // 2, 2)); x = 2.0 * b - 1
    y = x + awgn(x.shape, ebn0, 2, 2)
    return np.mean((y > 0) != b)

def qam16(ebn0):  # Gray mapping per axis: 00->-3, 01->-1, 11->+1, 10->+3; Es = 10, Eb = Es/4
    b = rng.integers(0, 2, (N // 4, 2, 2))  # symbol, axis, (msb, lsb)
    lvl = np.array([[-3, -1], [3, 1]])[b[..., 0], b[..., 1]]
    y = lvl + awgn(lvl.shape, ebn0, 4, 10)
    msb = y > 0; lsb = np.abs(y) < 2
    return np.mean(np.stack([msb, lsb], -1) != b)

lin = 10 ** (ebn0_db / 10)
sim = {"BPSK": [bpsk(e) for e in lin], "QPSK": [qpsk(e) for e in lin], "16-QAM": [qam16(e) for e in lin]}
theory = {"BPSK": 0.5 * erfc(np.sqrt(lin)), "QPSK": 0.5 * erfc(np.sqrt(lin)), "16-QAM": 3 / 8 * erfc(np.sqrt(0.4 * lin))}
print("Eb/N0(dB) " + " ".join(f"{k:>16s}" for k in sim))
for i, d in enumerate(ebn0_db):
    print(f"{d:9d} " + " ".join(f"{sim[k][i]:8.2e}/{theory[k][i]:7.1e}" for k in sim) + "   (simulated/theory)")

plt.figure(figsize=(6.5, 4.5))
for (k, v), c in zip(sim.items(), ["#0F2B33", "#F2604F", "#2F7D5B"]):
    plt.semilogy(ebn0_db, v, "o", color=c, label=f"{k} (simulated)"); plt.semilogy(ebn0_db, theory[k], "-", color=c, alpha=.6)
plt.xlabel("Eb/N0 (dB)"); plt.ylabel("Bit error rate"); plt.grid(alpha=.3, which="both"); plt.legend()
plt.title("BER over AWGN: simulation vs theory (lines)"); plt.tight_layout(); plt.savefig("results.png", dpi=120)
