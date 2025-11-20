import ee
import geemap
import geopandas as gpd
import numpy as np


ee.Authenticate()
ee.Initialize(project='etudos')


fbla=gpd.read_file(r"C:\Desenvolvimento\python\Georeferenciamento\Fazendas\FBLA\my_shapefile.shp")
cx=fbla.centroid.to_crs("epsg:4326").x[0]
cy=fbla.centroid.to_crs("epsg:4326").y[0]

fbla.to_crs("epsg:4326")


Map=geemap.Map(center=[cy,cx],zomm=10)


image=ee.ImageCollection("LANDSAT/LC08/C02/T1_L2").filterDate("2021-01-01","2022-04-28")


Map=geemap.Map(center=[cy,cx],zomm=10)

landsat_vis={
    "bands":["SR_B4","SR_B2","SR_B1"],
    "gama":1.4

}


Map.addLayer(image,landsat_vis,"LANDSAT/LC08/C02/T1_L2",True,1)

Map