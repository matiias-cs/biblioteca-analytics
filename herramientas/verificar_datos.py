"""Verifica el juego de datos sin mostrar respuestas. Requiere solo Python 3."""
from pathlib import Path
import csv,hashlib,sys
base=Path(__file__).resolve().parents[1]/'datos'
def revisar(grupo):
    carpeta = "publicos" if grupo == "_publicos" else "csv" + grupo
    for linea in (base/('manifest'+grupo+'.txt')).read_text().splitlines():
        archivo,n,huella=linea.split()
        texto=(base/carpeta/archivo).read_text(encoding='utf-8-sig')
        filas=list(csv.DictReader(texto.splitlines()))
        if len(filas)!=int(n) or hashlib.sha256(texto.encode()).hexdigest()!=huella:
            raise ValueError('El archivo cambió. Recupera el original de la descarga: '+archivo)
        print(f'{archivo:<20} {len(filas):>6} filas   OK')

if __name__=='__main__':
    try:
        for grupo in ('','_02','_03','_04','_05','_06','_07','_08','_09','_10','_11','_12','_13','_14','_15','_16','_17','_18','_19','_publicos'):
            revisar(grupo)
        print('Las 132 tablas simuladas y los 13 extractos públicos coinciden con sus originales.')
    except (ValueError,OSError) as exc:
        sys.exit(str(exc))
