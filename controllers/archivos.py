import pandas as pd

def leer_archivo(archivo):
    """
    Lee un archivo CSV o Excel y devuelve un DataFrame limpio.
    Detecta automáticamente si es CSV o Excel y limpia columnas duplicadas.
    """
    # Elegir método según extensión
    if archivo.endswith(('.xls', '.xlsx')):
        df = pd.read_excel(archivo, engine='openpyxl')
    else:
        # CSV, detecta encoding Windows
        df = pd.read_csv(archivo, encoding='latin1')

    # Limpiar nombres de columnas
    df.columns = df.columns.str.strip()
    cols = pd.Series(df.columns)
    for dup in cols[cols.duplicated()].unique():
        dup_idx = cols[cols == dup].index.tolist()
        for i, idx in enumerate(dup_idx, start=1):
            cols[idx] = f"{dup}_{i}"
    df.columns = cols

    # Asegurar que Latitude y Longitude sean float
    for col in ["Latitude", "Longitude"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Latitude", "Longitude"]).reset_index(drop=True)
    return df

