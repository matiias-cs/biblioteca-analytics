from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_06"

with TemporaryDirectory() as d:
    lago, almacen, mart = [Path(d) / x for x in ("lago", "almacen", "mart")]
    for carpeta in (lago, almacen, mart):
        carpeta.mkdir()
    for nombre in ("movimientos.csv", "pulseras.csv"):
        copyfile(base / nombre, lago / nombre)
        assert (base / nombre).read_bytes() == (lago / nombre).read_bytes()
    t = pd.read_csv(lago / "movimientos.csv")
    dim = pd.read_csv(lago / "pulseras.csv")
    assert (
        t.id_mov.is_unique
        and dim.id_pulsera.is_unique
        and t.id_pulsera.isin(dim.id_pulsera).all()
    )
    t["neto"] = (
        t.tipo.map({"Compra": 1, "Reembolso": -1, "Recarga": 0, "Envia": 0, "Recibe": 0})
        * t.soles
    )
    assert t.neto.notna().all()
    t.to_csv(almacen / "hechos.csv", index=False)
    dim.to_csv(almacen / "dim_pulseras.csv", index=False)
    destino = mart / "horas.csv"

    # La reconstrucción del mart depende solo del almacén.
    def publicar():
        mov = pd.read_csv(almacen / "hechos.csv")
        pul = pd.read_csv(almacen / "dim_pulseras.csv")
        u = mov.merge(pul, on="id_pulsera", validate="many_to_one")
        u["clave"] = u.pase + "-" + (u.minuto // 60).astype(str)
        resumen = u.groupby("clave").agg(filas=("id_mov", "size"), neto=("neto", "sum"))
        assert resumen.filas.sum() == len(mov)
        resumen.to_csv(destino)
        return destino.read_bytes()

    original = publicar()
    destino.unlink()
    assert original == publicar()
    print(destino.read_text(), end="")
