# Oklahoma City Homicide Data: Spatial Imputation

This project processes homicide data spanning three counties in Oklahoma. It uses **Pandas** and **GeoPandas** to handle missing geographic coordinates by calculating county centroids and performing surgical data imputation.

## 📌 Project Overview
The goal of this script is to ensure every entry in the homicide dataset has a usable latitude and longitude. When precise GPS coordinates are missing, the script "fills the gaps" using the geographic center (centroid) of the reported county.

## 🛠️ Tech Stack
* **Python 3.14
* **Pandas**: For data manipulation and cleanup.
* **GeoPandas**: For processing GeoJSON shapes and calculating centroids.
* **Shapely**: For geometric operations.

## 📂 Data Sources
* `homicides.csv`: Contains incident data, including county names and sporadic coordinates. The original dataset was downloaded from Kaggle @
https://www.kaggle.com/datasets/joebeachcapital/homicides
and was reduced to only OKC homicides... all geographic data was deleted, and county locations were given to entries randomly, by assigning one of three different OKC counties [Oklahoma, Cleveland, and Canadian] - this was purely for learning experience.
GEOGRAPHIC DATA IN THIS DATASET IS NOT ACCURATE!


* `ok_counties.geojson`: A geographic file containing the boundaries of all 77 Oklahoma counties. This file was downloaded from:
https://www.census.gov/cgi-bin/geo/shapefiles/index.php?year=2025&layergroup=Counties+%28and+equivalent%29 and converted to geoJSON file format in ArcGIS Pro.

## 🚀 How It Works
1. **Normalization**: Standardizes county names in both files using `.strip()` and `.capitalize()` to ensure a perfect "handshake" between datasets.
2. **Centroid Calculation**: Uses GeoPandas to find the geometric center of each county shape.
3. **Surgical Imputation**:
    * Copies existing coordinates to new `calcLat` and `calcLon` fields.
    * Creates a boolean mask to identify rows with missing coordinates.
    * Uses `.loc` and `.map` to fill only the missing rows with county-level data.
4. **Export**: Saves the enriched data to `homicides_cleaned.csv`.

## 📈 Example Results
| Status | Latitude (Original) | calcLat (Result) | Source |
| :--- | :--- | :--- | :--- |
| **Complete** | 35.4676 | 35.4676 | Original GPS |
| **Missing** | NaN | 35.5514 | County Centroid |

## ⚙️ Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/okc-homicide-spatial-data.git](https://github.com/yourusername/okc-homicide-spatial-data.git)
