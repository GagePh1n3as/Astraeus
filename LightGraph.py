
# Import libraries
import lightkurve as lk
import matplotlib.pyplot as plt
from astropy.time import Time 

subject = "TOI-175"

# Find observations of TOI-700 from TESS
search_result = lk.search_lightcurve(subject, mission="TESS")

# Display available observations
print(search_result)

# Download the first observation
lc = search_result[0].download()

# Clean the data
lc = lc.remove_nans()

# Normalize brightness
normalized_lc = lc.normalize()

# BTJD -> normie language 
calendar_time = Time(
    lc.time.value + 2457000.0, 
    format="jd",
    scale ="tdb"
).utc.datetime

print("\n Calendar Times:")
print("-" * 75)
print(f"{'BTJD' : <20} {'Calendar Time (UTC)'}")
print("-" * 75)

for btjd, date in zip(lc.time.value, calendar_time):
    print(f"{btjd : <20.5f} {date}")

# ORIGINAL LIGHT CURVE

# plt.figure creates a new graph
plt.figure(figsize=(12, 5))

# plt.scatter plots the individual points of the light curve x = time, y = brightness. 's' parameter controls size of points.
plt.scatter(
    lc.time.value,
    lc.flux.value,
    s=3
)
# sets all labels. pretty self-explanatory
plt.xlabel("Time (BTJD)")
plt.ylabel("Brightness (Flux)")
plt.title(f"Original TESS Light Curve - {subject}")

# adds gridlines
plt.grid(alpha=0.3)
plt.tight_layout()

# adds calendar time axis
ax = plt.gca()
ax2 = ax.twiny()

# Synchronize the two axes
ax2.set_xlim(ax.get_xlim())

# Get BTJD tick positions
btjd_ticks = ax.get_xticks()

# Convert BTJD ticks to calendar dates
tick_dates = Time(
    btjd_ticks + 2457000.0,
    format="jd",
    scale="tdb"
).utc.datetime

# Set tick positions and labels
ax2.set_xticks(btjd_ticks)
ax2.set_xticklabels([
    date.strftime("%Y-%m-%d %H:%M:%S") for date in tick_dates
])

ax2.set_xlabel("Calendar Date and Time (UTC)")


#displays the graph
plt.show()


# NORMALIZED LIGHT CURVE

plt.figure(figsize=(12, 5))

plt.scatter(
    normalized_lc.time.value,
    normalized_lc.flux.value,
    s=3
)

plt.axhline(1, linestyle="--", alpha=0.5)

plt.xlabel("Time (BTJD)")
plt.ylabel("Normalized Brightness")
plt.title(f"Normalized TESS Light Curve - {subject}")

plt.grid(alpha=0.3)
plt.tight_layout()

# adds calendar time axis
ax = plt.gca()
ax2 = ax.twiny()

# Synchronize the two axes
ax2.set_xlim(ax.get_xlim())

# Get BTJD tick positions
btjd_ticks = ax.get_xticks()

# Convert BTJD ticks to calendar dates
tick_dates = Time(
    btjd_ticks + 2457000.0,
    format="jd",
    scale="tdb"
).utc.datetime

# Set tick positions and labels
ax2.set_xticks(btjd_ticks)
ax2.set_xticklabels([
    date.strftime("%Y-%m-%d %H:%M:%S") for date in tick_dates
])

ax2.set_xlabel("Calendar Date and Time (UTC)")

plt.show()
