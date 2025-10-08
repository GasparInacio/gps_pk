from geopy.distance import geodesic

import pandas as pd
from pyproj import Transformer
from shapely.geometry import LineString, Point
from geopy.distance import geodesic
import numpy as np


def pk_interpolado(df, lat, lon):
    """
    Calcula el PK interpolado para una lat/lon sobre la línea definida en df.
    df debe tener columnas: 'PK', 'Latitude', 'Longitude'.
    """
    # Transformar lat/lon a coordenadas métricas (UTM)
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:32721", always_xy=True)
    coords_utm = [transformer.transform(lon_, lat_) for lon_, lat_ in zip(df['Longitude'], df['Latitude'])]

    traza = LineString(coords_utm)

    x, y = transformer.transform(lon, lat)
    punto = Point(x, y)

    dist_lineal = traza.project(punto)

    posiciones = [traza.project(Point(x_, y_)) for x_, y_ in coords_utm]
    pk_array = df['km'].to_numpy()

    pk_interp = np.interp(dist_lineal, posiciones, pk_array)

    # Coordenadas proyectadas sobre la traza
    punto_proyectado = traza.interpolate(dist_lineal)
    lon_proj, lat_proj = transformer.transform(punto_proyectado.x, punto_proyectado.y, direction="INVERSE")

    # Devuelve ambos: PK y coordenadas
    return pk_interp, (lat_proj, lon_proj)

