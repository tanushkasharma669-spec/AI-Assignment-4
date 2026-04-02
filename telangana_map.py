import geopandas as gpd
import matplotlib.pyplot as plt

# Load the shapefile
india = gpd.read_file("2011_Dist.shp")

# Filter only Telangana districts
telangana = india[india["ST_NM"] == "Telangana"]

# Fix coordinate system (prevents plotting errors)
telangana = telangana.to_crs(epsg=4326)

# Create figure
fig, ax = plt.subplots(figsize=(10,10))

# Plot the districts
telangana.plot(
    ax=ax,
    cmap="Set3",        # nice aesthetic colors
    edgecolor="black"
)

# Fix aspect ratio error
ax.set_aspect("auto")

# Title
plt.title("Telangana District Map", fontsize=16)

# Remove axis
plt.axis("off")

# Save image for assignment
plt.savefig("telangana_map.png", dpi=300, bbox_inches="tight")

# Show map
plt.show()