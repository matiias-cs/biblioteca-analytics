"""Verifica el juego de datos sin mostrar respuestas. Requiere solo Python 3."""
from pathlib import Path
import csv,hashlib,sys
base=Path(__file__).resolve().parents[1]/'datos'
def revisar():
    for linea in (base/'manifest.txt').read_text().splitlines():
        archivo,n,huella=linea.split()
        texto=(base/'csv'/archivo).read_text(encoding='utf-8-sig')
        filas=list(csv.DictReader(texto.splitlines()))
        if len(filas)!=int(n) or hashlib.sha256(texto.encode()).hexdigest()!=huella:
            raise ValueError('El archivo cambió. Recupera el original de la descarga: '+archivo)
        print(f'{archivo:<20} {len(filas):>6} filas   OK')
    print('Los ocho archivos coinciden con la edición 01.')
if __name__=='__main__':
    try:
        revisar()
    except (ValueError,OSError) as exc:
        sys.exit(str(exc))
