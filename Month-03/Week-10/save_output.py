import geopandas as gpd

wards = gpd.read_file("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards.gpkg", layer="wards")
wards.to_file("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards.gpkg", layer="wards_copy")
wards.drop(columns="geometry").to_csv("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards_copy.csv", index=False)

print(gpd.list_layers("data/GeoDev_Lab_Month3_Starter_Data/data/processed/wards.gpkg"))