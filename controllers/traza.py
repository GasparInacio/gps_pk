from shapely.geometry import LineString
from pyproj import Transformer
import numpy as np

def armar_traza(df, num_puntos):
    """
        Crea una traza suavizada a partir de las coordenadas del DataFrame.
        Devuelve un LineString.
        """
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:32721", always_xy=True)
    coords = [transformer.transform(lon, lat) for lon, lat in zip(df['Longitude'], df['Latitude'])]
    traza = LineString(coords)

    # Interpolación para suavizar
    distances = np.linspace(0, traza.length, num_puntos)
    smoothed_coords = [traza.interpolate(d) for d in distances]
    smoothed_coords = [(p.x, p.y) for p in smoothed_coords]

    traza_suavizada = LineString(smoothed_coords)
    return traza_suavizada