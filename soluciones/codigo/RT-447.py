"""RT-447 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

import numpy as np
import pandas as pd
from soporte19 import mensual

x = mensual()
rng = np.random.default_rng(19)
v = x[x.mes == 8].sort_values("cuenta").margen.to_numpy()
sim = rng.choice(v, size=(2000, len(v)), replace=True).mean(axis=1)
r = pd.DataFrame(
    {
        "percentil": [5, 50, 95],
        "centimos": np.rint(np.percentile(sim, [5, 50, 95], method="linear") * 100),
    }
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
