from shapely.geometry import Point
from pyproj import Transformer

def calcular_pk(traza, lat, lon):
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:32721", always_xy=True)
    x, y = transformer.transform(lon, lat)
    punto = Point(x, y)

    dist_lineal = traza.project(punto)

    punto_proyectado = traza.interpolate(dist_lineal)
    lon_proj, lat_proj = transformer.transform(punto_proyectado.x, punto_proyectado.y, direction="INVERSE")

    return dist_lineal, (lat_proj, lon_proj)
