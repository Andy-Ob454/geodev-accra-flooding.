import geopandas as gpd

wards = gpd.read_file("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards.gpkg", layer="wards")

print(wards.head())
print("Rows and Columns:", wards.shape)
print(wards.geometry.type.value_counts())
print("CRS:", wards.crs)
print("Bounds:", wards.total_bounds) # this will print the total bounds of the geometry in the GeoDataFrame 