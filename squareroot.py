"""Square-root law of randomness, from scratch.

Run:  python squareroot.py
Needs: pip install numpy matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
coin = [-1, 1]                      # +1 or -1 each step

# 1,000 walkers, 400 coin flips each
steps = rng.choice(coin, (1000, 400))
walks = steps.cumsum(axis=1)        # position after each flip

# How spread out are the walkers after 25, 100, 200, 400 steps?
for n in (25, 100, 200, 400):
    print(f"after {n:>3} steps: spread = {walks[:, n - 1].std():5.1f}  "
          f"(sqrt({n}) = {np.sqrt(n):5.1f})")

# Chance of being within 10 of the start after 100 steps
near = (np.abs(walks[:, 99]) <= 10).mean()
print(f"\nwithin 10 of start after 100 steps: {near:.0%}")

# Stock-style scaling: daily move 0.01, 252 trading days
daily = 0.01
paths = rng.choice(coin, (20000, 252)) * daily
yearly = paths.sum(axis=1)
print(f"yearly spread: {yearly.std():.3f}  "
      f"(0.01 * sqrt(252) = {daily * np.sqrt(252):.3f})")

# ---- Chart ----
x = np.arange(1, 401)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(x, walks[:200].T, lw=0.4, alpha=0.35)
ax.plot(x, np.sqrt(x), "k--", lw=2, label="+1 std dev  (sqrt n)")
ax.plot(x, -np.sqrt(x), "k--", lw=2)
ax.axvline(100, color="red", lw=1)
ax.set_title("1,000 random walks: spread grows like sqrt(steps)")
ax.set_xlabel("steps")
ax.set_ylabel("position")
ax.legend()
plt.tight_layout()
plt.savefig("squareroot.png", dpi=150)
print("\nSaved chart to squareroot.png")
plt.show()
