Ran list files and sizes in Resueltos/Fotos
Ran summarize Resueltos/Fotos groups and total size
Used tool: invoke_subagent
Used tool: invoke_subagent
Used tool: invoke_subagent
Used tool: invoke_subagent

Estoy revisando las 76 imágenes en `Resueltos/Fotos/` en paralelo (pesan 24.6 MB en total, así que en la CG50 —que tiene 16 MB totales— vamos a filtrar justo los modelos que no se repiten y cubren todo). En unos segundos te paso la selección óptima con los nombres exactos de archivo y cuánto ocupa.

Analyzed RESUELTOS_Δt_cte_EVENTOSPROPIOS_p6.jpg

Ya terminé de catalogar **Delta T**, **Dinámica** y **Variables Aleatorias** (y encontré el detalle clave del stock que se reinicia al final del día en `EVENTOSPROPIOS_p6`). Apenas termine en unos segundos el catálogo de las 39 fotos de **EaE**, te paso la selección óptima completa para la CG50 + la explicación de stock perecedero.

Revisé las **76 fotos** (`24.6 MB` en total). Como la Casio fx-CG50 tiene **16 MB totales de flash** (y entre KhiCAS, NOTES y el sistema te quedan aprox. **8 a 10 MB libres**), no entra todo: abajo te armé la **selección quirúrgica de ~15 fotos (~5.2 MB)** descartando duplicados, ejercicios sin diagrama y todo lo que ya cubren tus 5 láminas + tus scripts.

---

### 1. Primero: ¿cómo es el Análisis cuando el stock se reinicia al final del día?
La única foto que muestra eso es **`RESUELTOS_Δt_cte_EVENTOSPROPIOS_p6.jpg`** (Droguería *ACTOP* vacunas, descarta el sobrante al cierre del día):
* **NO existe `STOCK` como Variable de Estado** (porque no se arrastra de un día al siguiente).
* **Variable de Estado = `BEN` (Beneficio / `$` acumulado)** — coincide con el Resultado, porque lo único que evoluciona y persiste día a día es la plata acumulada.
* **Eventos Propios:** `Entra $ por Venta`, `Sale $ por Multa`, `Sale $ por Sobrante`.
* **Comprometidos anteriores/futuros y TEF:** `---` (vacío).
* **Ecuaciones STELLA:**
  * `BEN(t) = BEN(t - dt) + (E$ - S$) * dt` (`INIT BEN = 0`)
  * `E$ = IF (Q > D) THEN (D * 2) ELSE (Q * 2)`
  * `S$ = IF (Q > D) THEN (Q - D) * 1.2 ELSE (D - Q) * 1.85`

---

### 2. Qué fotos llevarte de cada carpeta (y cuáles descartar)

#### A) `Variables Aleatorias` (10 fotos / 2.5 MB) $\to$ **Descartar 9, llevar 0 o 1 (~0.1 MB)**
* **Descartá** `TP4_*` y `VA_GUÍATPs_EJ_1/2` y `VA_otros`: tus scripts (`lin.py`, `fdp.py`, `part.py`) resuelven todo eso mejor (y en `TP4` los de rechazo ni siquiera desarrollan el diagrama).
* **Única opcional (102 KB):** `VA_parcial.jpg` — modelo real de parcial Oct 2024 con un V/F teórico + racional + diagrama de rutina limpio.

#### B) `RESUELTOS - DeltaT cte` (14 fotos / 4.7 MB) $\to$ **Llevar 5 fotos (~1.7 MB)**
* **`EVENTOSPROPIOS_p6.jpg`** — **IMPRESCINDIBLE:** el único stock perecedero diario (ACTOP vacunas).
* **`EVENTOSPROPIOS_p4.jpg` + `p5.jpg`** — Banco de sangre: stock con reposición periódica (`MOD(T,7)=0`) + perturbaciones aleatorias (`R1/R2`), análisis + diagrama completo.
* **`EVENTOSPROPIOS_p10.jpg`** *(con `p9` si querés el enunciado)* — Estación de servicio: stock con costo de mantenimiento diario + **bucle interno de clientes por día (`CCI`)** + ganancia neta.
* **`MÁSEVENTOS_p1.jpg`** *(o `p2.jpg`)* — Único ejemplo acá de análisis $\Delta t$ con **eventos comprometidos y TEF**.
* **Descartá:** `p1`, `p2` (colas/subte sin diagrama), `p3` (Stella), `p7`/`p8` (opcional solo si querés salto `T = T + DE`), `p11`/`p12` (similar a `p4/p5`).
* *Nota:* En esta carpeta de fotos no hay diagramas de Stock clásico con `FLL/CVP/CVA/SMR`; para eso seguí usando los recortes de [Metodologia Delta T_CLASE2_ERICA.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Metodologia%20Delta%20T_CLASE2_ERICA.pdf) y [Metodología DT Cte_con perturbaciones.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Metodolog%C3%ADa%20DT%20Cte_con%20perturbaciones.pdf).

#### C) `RESUELTOS - DeltaT cte - Simulación Dinámica` (13 fotos / 4.5 MB) $\to$ **Llevar SOLO 3 fotos (~1.2 MB)**
Tenías razón: son casi todos clones y `OTROS_p1..p6` usan funciones de libro (`GRAPH`, `STEP`, `DELAY`) que no entran. Con estos **3** cubrís todo STELLA:
* **`RESUELTOS_SIMULACIÓN_DINÁMICA_p1.jpg`** (Microbios) — Stock + **Máximo histórico (`MAY`)** + acumulador de proporción (`PDM`).
* **`RESUELTOS_SIMULACIÓN_DINÁMICA_p4.jpg`** (Correspondencia) — Stock + **Contador booleano (`sexco`)** para porcentaje de tiempo (`POREX`).
* **`RESUELTOS_SIMULACIÓN_DINÁMICA_p6.jpg`** (BigMac) — Reposición periódica (`MOD(TIME,24)=6`) + **Acumulador de costos y beneficios (`BEN`, `DES`, `VP`)**.
* **Descartá las otras 10** (`p2, p3, p5, p7` y todo `OTROS_p1..p6` $\to$ ahorrás `3.3 MB`).

#### D) `RESUELTOS - EaE (NS, TC, STOCK)` (39 fotos / 12.9 MB) $\to$ **Llevar SOLO 6 fotos (~2.2 MB)**
Descartá todo lo que ya cubren tus 5 láminas (`NS_p1`, `TC_p10/p11`), duplicados impresos (`STOCK_p10/p15/p16`, `TC_p5`) y enunciados sin diagrama. Llevá solo los **diagramas completos de los patrones que te faltaban**:
* **`EaE_NS_p4.jpg`** — **Transporte / Batch capacidad `C`** (ascensor: `NS = NS - C`).
* **`EaE_NS_p6.jpg`** — **`N` puestos / `N` colas (`TPSP[N]`, `TPSG[M]`) + arrepentimiento** (Veterinaria).
* **`EaE_STOCK_p5.jpg`** *(o `p14.jpg`)* — **Stock en EaE** (periódico con desperdicio `p5`, o mixto pastelería `p14`).
* **`EaE_STOCK_p9.jpg`** — **Mantenimiento por umbral (`CANTMSG >= 100`)** en EaE (casilla e-mail).
* **`EaE_STOCK_p12.jpg`** — **Multi-insumo / ensamblaje (`STA >= M AND STB >= N`)** con EFC `Fabrica`.
* **`EaE_TC_p2.jpg`** — **TC `N` puestos + evento secundario en recurso** (remisería con carga de combustible sumando `DE` a `TC[i]` + arrepentimiento).

---

### Balance final para la Casio fx-CG50
* **Total de esta selección:** **15 fotos $\approx$ 5.2 MB** (más tus 5 láminas de antes $\approx$ 6–7 MB total $\to$ **entra en la CG50** junto con KhiCAS y `NOTES/SIMUL/`).
* Si querés, te armo una carpeta limpia `Resueltos/ParaCG50/` copiando automáticamente solo estas 15 elegidas (e incluso optimizándoles el peso JPG sin perder legibilidad para que ocupen menos de 2 MB y te sobre espacio de sobra). ¿Querés que la arme?
