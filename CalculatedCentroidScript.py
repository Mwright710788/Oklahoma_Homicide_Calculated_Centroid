import pandas as pd
import geopandas as gpd

##load datasets
df = pd.read_csv("homicides.csv")
gdf = gpd.read_file("okCounties.geojson")

##normalize county names in both datasets to ensure they match
df["cleanName"] = df["county"].str.strip().str.capitalize()
gdf["cleanName"] = gdf["NAME"].str.strip().str.capitalize()

##calculate county centroid for each county in okCounties dataset
gdf["county_lat"] = gdf.geometry.centroid.y
gdf["county_lon"] = gdf.geometry.centroid.x

##create the index of the gdf to be cleanName
gdf.set_index("cleanName")["county_lat"]
gdf.set_index("cleanName")["county_lon"]

##create new columns in df for calculated Lat / Long 
##and copy original coordindates
df["calcLat"] = df["latitude"]
df["calcLon"] = df["longitude"]

##create a mask for rows where calcLat / calcLon are null
latMask = df["calcLat"].isnull()
lonMask = df["calcLon"].isnull()

##for rows where calcLat / calcLon are null, 
##fill in the values from the gdf using the cleanName as the key
lookupLat = gdf.set_index("cleanName")["county_lat"]
lookupLon = gdf.set_index("cleanName")["county_lon"]

##use .loc to fill in the missing coordinate values in df
df.loc[latMask, "calcLat"] = df.loc[latMask, "cleanName"].map(lookupLat)
df.loc[lonMask, "calcLon"] = df.loc[lonMask, "cleanName"].map(lookupLon)

##export to csv
df.to_csv("homicides_with_coords.csv", index=False)

print("\n")
print("File successfully processed. CSV file created!")