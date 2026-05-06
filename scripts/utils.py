import pandas as pd

def read_csv_files(file_paths):
    """
    Читает CSV-файлы и возвращает список словарей
    с полями title, ctr и retention_rate.
    """
    dfs = []

    for path in file_paths:
        df = pd.read_csv(path)
        dfs.append(df)

    combined = pd.concat(dfs, ignore_index=True)
    result = combined[["title", "ctr", "retention_rate"]].copy()
    result["ctr"] = result["ctr"].astype(float)
    result["retention_rate"] = result["retention_rate"].astype(float)

    return result