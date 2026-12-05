
import lightkurve as lk
import matplotlib.pyplot as plt

# 1. Search NASA's TESS archive for TOI-700
search_result = lk.search_lightcurve(
    "TOI 700",
    mission="TESS"
)

# 2. Display available observations
print(search_result)

# 3. Download the first available observation
lc = search_result[0].download()

# 4. Remove missing measurements
lc = lc.remove_nans()

# 5. Normalize the brightness
normalized_lc = lc.normalize()

# 6. Plot brightness against time
plt.figure(figsize=(12, 6))

plt.scatter(
    normalized_lc.time.value,
    normalized_lc.flux.value,
    s=3
)

plt.xlabel("Time (BTJD)")
plt.ylabel("Normalized Brightness (Relative Flux)")
plt.title("TESS Light Curve of TOI-700")

plt.grid(alpha=0.3)
plt.tight_layout()

plt.show()
