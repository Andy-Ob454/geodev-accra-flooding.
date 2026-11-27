import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards.gpkg", layer="wards")
facilities = gpd.read_file("data/GeoDev_Lab_Month3_Starter_Data/data/processed/facilities.gpkg", layer="facilities")

fig, ax = plt.subplots(figsize=(7,8))
wards.plot(ax=ax, color="#E6F2F3", edgecolor="#037E8E")
facilities.plot(ax=ax, color="#F2A104", markersize=15)
ax.set_title("Health Facilities in Ibadan North", fontsize=16)
ax.set_axis_off()

fig.savefig("Month-03/Week-10/facilities_map.png", dpi=300, bbox_inches="tight")
print("Map saved to facilities_map.png")
