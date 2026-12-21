# Plan de Estudio 54 hs + Mecanización — Final Simulación (UTN FRBA)

> [!IMPORTANT]
> **Ventana real:** 20/12 13:00 → 22/12 19:00 (**54 hs totales**, ~26–28 hs netas de estudio sin quemarte).
> **Estructura real del examen (según [TP_Parcial_A.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_Parcial_A.doc) a [TP_ Parcial_D.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_%20Parcial_D.doc) y [TP10.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP10.pdf)/[TP11.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP11.pdf)):**
> 1. **FDP:** Hallar constante `k`/`a`, elegir método (Inversa o Rechazo), despejar y diagramar rutina (**100% asistido con tus scripts de CG50**).
> 2. **Análisis Previo (2 sistemas — uno EaE y uno $\Delta t$):** Cantidad de simulaciones, Metodología, Tabla de Variables (Exógenas/Endógenas), Clasificación de Eventos (TEI o Propios/Comprometidos) y TEF.
> 3. **Diagrama de Flujo completo** de uno de los dos sistemas (EaE o $\Delta t$).
> 4. **Simulación Dinámica (STELLA):** Pasar de **SED ↔ Diagrama de Bloques**, redactar enunciado/clasificar variables y **proponer un resultado nuevo** en bloques y ecuaciones.

---

## 1. Cronograma de 54 Horas (Mapeado al Repositorio)

### Hoy — Día 1 (20/12, 13:30 a 22:30 — ~8 hs netas)
**Objetivo:** Dejar **Bloque 1 + Bloque 2** 100% blindados (con la Casio ya probada) y arrancar **Bloque 3 (EaE base)**.

| Horario | Bloque | Qué hacer exactamente | Archivos del repo a usar |
| :--- | :--- | :--- | :--- |
| **13:30 – 15:00** | **CG50 + Bloque 2** | Cargar [fdp.py](file:///home/mateo/Desktop/repos-github/simulacion/Scripts/fdp.py), [rechazo.py](file:///home/mateo/Desktop/repos-github/simulacion/Scripts/rechazo.py) y [rng.py](file:///home/mateo/Desktop/repos-github/simulacion/Scripts/rng.py) en KhiCAS. Probar todos los casos de [README_CG50.md](file:///home/mateo/Desktop/repos-github/simulacion/Scripts/README_CG50.md). Memorizar la tabla de criterios y los 2 diagramas de rutina (Inversa y Rechazo + Partida). | [Variables aleatorias - Tipos de funciones.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/Variables%20aleatorias%20-%20Tipos%20de%20funciones.pdf), [Variables Aleatorias.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/Variables%20Aleatorias.pdf) |
| **15:00 – 16:30** | **Bloque 1** | Fijar definiciones teóricas (TP1) y mecanizar la **Tabla de Análisis Previo** (Variables + Eventos + criterio `EaE vs Δt`). | [TP1.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP1.pdf), [Clasificación de Variables y Eventos.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/Clasificaci%C3%B3n%20de%20Variables%20y%20Eventos.pdf), [Tabla Ev Independientes_2023.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Tabla%20Ev%20Independientes_2023.pdf) |
| **16:30 – 17:00** | *Pausa* | Despejar cabeza. | — |
| **17:00 – 19:30** | **Bloque 3 (EaE Base)** | Mecanizar el esqueleto EaE: **1 puesto 1 cola**, **N puestos 1 cola**, **N puestos N colas**, **Vaciamiento (`TPLL = HV`)** y **Métodos de cálculo de `PPS`** (con vs sin vaciamiento). | [Ejercicio Un puesto Una Cola.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/Ejercicio%20Un%20puesto%20Una%20Cola.pdf), [N puestos UNA cola.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/N%20puestos%20UNA%20cola.pdf), [N puestos N colas.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/N%20puestos%20N%20colas.pdf), [METODOS DE CALCULO.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/METODOS%20DE%20CALCULO.pdf) |
| **19:30 – 20:30** | *Cena / descanso* | — | — |
| **20:30 – 22:30** | **Bloque 3 (TC)** | Dominar **Tiempo Comprometido (1, 2 y N puestos)** y sus fórmulas de resultados (`STE`, `STO`, `PPS` sin evento SALIDA). Resolver 2 ejercicios de la guía. | [Tiempo Comprometido 1 - 2 - N puestos.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/Tiempo%20Comprometido%201%20-%202%20-%20N%20puestos.pdf), [Tiempo Comprometido Resultados.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/Tiempo%20Comprometido%20Resultados.pdf) |

---

### Mañana — Día 2 (21/12, 09:00 a 22:00 — ~10 hs netas)
**Objetivo:** Liquidar **patrones avanzados de EaE**, todo **Bloque 4 ($\Delta t$)** y todo **Bloque 5 (Simulación Dinámica)**.

| Horario | Bloque | Qué hacer exactamente | Archivos del repo a usar |
| :--- | :--- | :--- | :--- |
| **09:00 – 11:30** | **Bloque 3 (Patrones EaE)** | Practicar los "módulos enchufables" sobre el diagrama base: **Prioridades**, **Arrepentimiento**, **Mantenimiento/Intermitentes**, **Transporte** y **Stock en EaE**. | [Colas con Prioridades.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/Colas%20con%20Prioridades.pdf), [ARREPENTIMIENTO.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/ARREPENTIMIENTO.pdf), [Mantenimiento.docx](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/Mantenimiento.docx), [Transporte.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/Transporte.pdf), [Almacenamiento Intermedio_EAE.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/EaE/Almacenamiento%20Intermedio_EAE.pdf) |
| **11:30 – 13:00** | **Práctica EaE** | Hacer de cero 2 ejercicios integradores de EaE (con vectores + arrepentimiento o prioridades) y contrastar contra soluciones. | [TP2  -  Ejercitacion.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP2%20%20-%20%20Ejercitacion.pdf), [Simulacion Guia Oficial TP 2020.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Guias/Simulacion%20Guia%20Oficial%20TP%202020.pdf) (Ej. 1, 2, 10, 12, 15) |
| **13:00 – 14:30** | *Almuerzo* | — | — |
| **14:30 – 17:30** | **Bloque 4 ($\Delta t$ Constante)** | Fijar la plantilla $\Delta t$ ("mirada hacia atrás"). Entender **Stock (3 casos)**, **CVP vs CVA vs Mixto**, ganancia diaria (ej. diarios/pan/medialunas) y **Perturbaciones con inercia**. | [METODOLOGIA DELTA T CONSTANTE.pptx.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/METODOLOGIA%20DELTA%20T%20CONSTANTE.pptx.pdf), [Ejercicios de Stock Diferencias.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Ejercicios%20de%20Stock%20Diferencias.pdf), [Metodologia Delta T_CLASE2_ERICA.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Metodologia%20Delta%20T_CLASE2_ERICA.pdf), [Metodología DT Cte_con perturbaciones.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Metodolog%C3%ADa%20DT%20Cte_con%20perturbaciones.pdf) |
| **17:30 – 18:00** | *Pausa* | — | — |
| **18:00 – 20:30** | **Bloque 5 (Dinámica)** | Mecanizar **Diagrama de Bloques ↔ SED (STELLA)**: Stocks, Flujos, Auxiliares, Conectores y los 4 patrones de Stocks (Contador, Acumulador de costos, Máximo, Mínimo). | [SIMULACIÓN DINÁMICA.pptx.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Dinamica/SIMULACI%C3%93N%20DIN%C3%81MICA.pptx.pdf), [Sim Dinámica_Variables Flujo y Almacenamiento.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Dinamica/Sim%20Din%C3%A1mica_Variables%20Flujo%20y%20Almacenamiento.pdf), [TP8 - propuesta de resolución.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP8%20-%20propuesta%20de%20resoluci%C3%B3n.pdf) |
| **20:30 – 22:00** | **Simulacro #1** | Resolver **Parcial B** completo en papel y corregir contra [TP11.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP11.pdf) (que es la resolución de Parcial B). | [TP_ Parcial_B.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_%20Parcial_B.doc), [TP11.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP11.pdf) |

---

### Día del Examen — Día 3 (22/12, 09:00 a 17:30 — ~6.5 hs netas)
**Objetivo:** Hacer simulacros cronometrados con los modelos reales de examen, pulir errores tontos y llegar fresco a las 19:00.

| Horario | Actividad | Archivos del repo |
| :--- | :--- | :--- |
| **09:00 – 11:00** | **Simulacro #2 (Cronometrado 1h45m):** Resolver **Parcial A** y **Parcial C** completos (usando tu CG50 en los puntos de FDP como en el examen real). | [TP_Parcial_A.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_Parcial_A.doc), [TP_ Parcial_C.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_%20Parcial_C.doc) |
| **11:00 – 12:30** | **Simulacro #3:** Resolver **Parcial D** + revisar [TP10.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP10.pdf) (teoría $\Delta t$ + TEF + ejercicio resuelto). | [TP_ Parcial_D.doc](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP_%20Parcial_D.doc), [TP10.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP10.pdf) |
| **12:30 – 14:30** | *Almuerzo + descanso real* | — |
| **14:30 – 16:30** | **Repaso quirúrgico de huecos:** Repasar únicamente lo que te trabó en los 3 simulacros (ej. vaciamiento, condiciones iniciales, ventas atrasadas/mixtas, o bloques STELLA de máximo/mínimo). Revisar [templatesDiagrama.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/templatesDiagrama.pdf) y [TP Prueba de Escritorio.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP%20Prueba%20de%20Escritorio.pdf). | [templatesDiagrama.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/templatesDiagrama.pdf), [TP Prueba de Escritorio.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Misc/TP%20Prueba%20de%20Escritorio.pdf) |
| **16:30 – 17:15** | **Chequeo final CG50 + Hoja mental:** Verificar batería de la Casio, Radianes en KhiCAS, y correr 1 prueba de `sfdp`, `slineal`, `srech`, `spart`, `scong`, `scmed`. | [README_CG50.md](file:///home/mateo/Desktop/repos-github/simulacion/Scripts/README_CG50.md) |
| **17:15 – 19:00** | **Cero estudio nuevo.** Descansar, comer algo liviano e ir a rendir tranquilo. | — |

---

## 2. Mecanización Rápida por Bloque (Chuleta Mental)

### Bloque 1 — Tabla de Análisis Previo (no regalar nunca puntos acá)
1. **Clasificación de Variables (siempre igual):**
   - **Exógenas → Datos:** Variables no controlables dadas por **f.d.p.** (intervalo entre arribos `IA`, tiempo de atención `TA`, demanda diaria `VD`, demora de entrega `DE`, etc.). *Los costos fijos unitarios (\$10/u) son constantes, NO van como Datos f.d.p.*
   - **Exógenas → Control:** Lo que el decisor varía para ensayar escenarios (cantidad de puestos `N`, stock de reposición `SR`, tamaño de pedido `TP`, capacidad del servidor, cantidad a producir `Q`). *Ojo: si el enunciado NO pide optimizar nada, poné "No tiene" y Cantidad de Simulaciones = 1; si tiene variable de control, Cantidad de Simulaciones = N (tantas como escenarios a probar).*
   - **Endógenas → Estado:** Lo que cambia al ocurrir un evento (`NS`, `NC`, `Stock`, `TC`, `VOL_AGUA`). *Regla de oro (relación circular): todo evento modifica una variable de estado, y toda variable de estado es modificada por al menos un evento.*
   - **Endógenas → Resultado:** Las métricas que pide el enunciado (`PPS`, `PEC`, `PTO`, `Costo Total`, `% arrepentidos`, `Ganancia mensual`).
2. **Decisión `EaE` vs `Δt Constante` (3 preguntas en orden):**
   - ¿Los datos son **densidades** (unidades/día, clientes/hora) o **intervalos entre eventos** (minutos entre llegadas)? → Densidades = $\Delta t$; Intervalos = `EaE`.
   - ¿Qué unidad de tiempo tienen los costos/períodos fijos (ej. alquiler/día, almacenamiento/día, compras mensuales)? → Si hay mezcla (llegadas por minuto pero almacenamiento por día), mirar [Ejercicios de Stock Diferencias.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/DT/Ejercicios%20de%20Stock%20Diferencias.pdf): podés hacer $\Delta t = 1\text{ día}$ con subrutina `EaE` interna para acumular `VD`!
   - ¿El modelo pide detalle intra-evento (cola, tiempo de espera de cada cliente, tiempo ocioso exacto de cada servidor)? → `EaE`.

---

### Bloque 2 — Mecanización FDP (Papel + Casio fx-CG50)

> [!TIP]
> En el examen, **no copies solo el resultado final de la CG50**: copiá los 4 renglones que te muestra la tabla del script (`CONST`, `fx`, `CANON`/`COMP_CUAD`, `Fx`, `X_R` o `xMAX_M`/`EFIC_PCT`) y dibujá el diagrama de rutina. Te lleva 2 minutos y tenés 0 errores algebraicos.

1. **Árbol de elección del método (criterio exacto de cátedra):**
   - **Equiprobable** → Inversa (`slineal(a,b)` o `sfdp`).
   - **Lineal** → Inversa **completando cuadrados** (`slineal(a,b,wa,wb)` o `spunto(a,b,x0,y0)`).
   - **Cuadrática** → Pasar a forma canónica $a(x-h)^2 + k_c$ (`sfdp` lo hace solo):
     - Si $k_c = 0$ → **Inversa** por sustitución $u = x - h$ (da raíz cúbica).
     - Si $k_c \neq 0$ → **Rechazo** (hallar $M$ y eficiencia $e = \frac{1}{M(b-a)}$).
   - **Exponencial / Asintótica ($g(x)/h(x)$) / Trigonométrica** → **Inversa** (`sfdp`).
   - **Función Partida (por tramos)** → **Rechazo** (`spart`). En el diagrama, después de calcular $x_1$ e $y_1$, ponés un rombo por tramo para elegir qué $f_i(x_1)$ comparar con $y_1$.
2. **Los 2 diagramas de rutina que tenés que saber dibujar con los ojos cerrados:**
   - **Rutina Inversa:** `Inicio → Generar R (U(0,1)) → X = F⁻¹(R) → Retorno(X)`.
   - **Rutina Rechazo:** `Inicio → (a) Generar R1, R2 → x1 = a + (b-a)*R1; y1 = M*R2 → ¿y1 <= f(x1)? → [NO: volver a (a)] / [SÍ: X = x1 → Retorno(X)]`.

---

### Bloque 3 — Patrones EaE (Esqueleto + Módulos)
1. **Esqueleto base (`1 puesto / 1 cola`):**
   - **C.I.:** `T = 0`, `NS = 0`, `TPLL = 0` (o primer `IA` si no entra nadie en `t=0`), `TPS = HV`, acumuladores en `0`.
   - **Decisión de próximo evento:** `TPLL <= TPS` (o buscar `MENOR(TPS(i))` con vectores para `N` puestos).
   - **Rama Llegada:** `T = TPLL`, generar `IA`, `TPLL = T + IA`, `NS = NS + 1`, `CLL = CLL + 1`, `STLL = STLL + T` → si `NS == 1` (o `NS <= N` en `N` puestos 1 cola): acumular `STO = STO + (T - ITO)`, generar `TA`, `TPS = T + TA`.
   - **Rama Salida:** `T = TPS`, `NS = NS - 1`, `STS = STS + T` → si `NS >= 1` (o `NS >= N` en `N` puestos 1 cola): generar `TA`, `TPS = T + TA`; sino `TPS = HV`, `ITO = T`.
   - **Cierre y Vaciamiento:** ¿`T >= TF`? → Si SÍ: ¿`NS == 0`? → Si NO: `TPLL = HV` y volver al ciclo (solo salen hasta vaciar). Si SÍ: calcular resultados (`PPS = (STS - STLL)/NT`, `PTO = STO*100/T`, `PEC = (SPS - STA)/NT`). *Si NO hay vaciamiento, reemplazar `STLL/STS` por método de áreas: en cada evento ANTES de actualizar `NS` y `T`, hacer `SPS = SPS + (Tprox - T) * NS`.*
2. **Tiempo Comprometido (`TC`):**
   - **Cuándo usarlo:** Cuando el enunciado dice *"el tiempo de atención se conoce al momento de llegar"* (o no depende del estado futuro).
   - **Ventaja gigante:** **NO existe el evento SALIDA en la TEI** (solo `LLEGADA`, `TEF = [TPLL]`).
   - En cada llegada (para 1 puesto; con `N` puestos elegís el menor `TC(i)`):
     - Si `T >= TC`: puesto ocioso → `STO = STO + (T - TC)`, `TC = T + TA`, espera = `0`.
     - Si `T < TC`: espera en cola → `STE = STE + (TC - T)`, `TC = TC + TA`.
   - `SPS = STE + STA`, `PPS = (STE + STA)/NT`, `PEC = STE/NT`, `PTO = STO*100/TC` (al final `T` efectivo es `max(T, TC)`).
3. **Los 4 módulos enchufables:**
   - **Arrepentimiento:** Al llegar (antes de `NS = NS + 1`), evaluar condición de cola (`NS` o `NC`) y si es probabilístico tirar `R`: si abandona, incrementar `CARR` y volver sin sumar a `NS`.
   - **Prioridades:** En llegada bifurcás a `NS1` o `NS2`; en salida del puesto, preguntás primero `¿NS1 > 0?` (atender cola prioritaria), solo si `NS1 == 0` preguntás `¿NS2 > 0?`.
   - **Intermitente / Mantenimiento:** Agregás evento en TEF (`TPIM` / `TPFM` o bandera `MANT`) que bloquea asignación al puesto (`TPS = HV` cuando termina el actual o interrumpe) y programa fin de mantenimiento.
   - **N puestos / N colas:** Elegís cola con función `MenorCola(NS)` (si empata, criterio del enunciado, ej. 60/40 con `R`) y en la comparación principal buscás `i = MenorTPS(TPS)` para comparar `TPLL <= TPS(i)`.

---

### Bloque 4 — Patrones $\Delta t$ Constante
1. **Orden INAMOVIBLE en cada vuelta** (ver [TP10.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Resueltos/TP10.pdf) pág. 1):
   1. `T = T + Δt` (avanzar reloj — mirada hacia atrás).
   2. **Eventos comprometidos en $\Delta t$ anteriores** (ej. `¿T == FLL?` → llega pedido `ST = ST + TP`, `FLL = HV`, saldar atrasadas si hay `CVA`).
   3. **Eventos propios del $\Delta t$** (generar `VD` / demanda diaria, descontar stock, calcular ventas perdidas/atrasadas, acumular `CAL`, ingresos/egresos del día).
   4. **Eventos comprometidos para $\Delta t$ futuros** (ej. `¿ST <= SR y FLL == HV?` → emitir pedido: generar `DE`, `FLL = T + DE`, acumular `CEP`).
   5. ¿`T >= TF`? → NO vuelve a 1; SÍ calcula y muestra resultados.
2. **Stock — Diferencia clave entre CVP, CVA y Mixto:**
   - **Ventas Perdidas (`CVP`):** Si `ST < VD` → `CVP = CVP + (VD - ST)*c_vp`, `ST = 0`.
   - **Ventas Atrasadas (`CVA`):** `ST = ST - VD` (se permite `ST < 0`!); si `ST < 0`, `CVA = CVA + abs(ST)*c_va` (o costo por faltante del día); cuando llega pedido `ST = ST + TP` absorbe la deuda automáticamente!
   - **Mixto (espera solo si `DE` o `FLL - T <= k`):** Si `ST < VD`, evaluás si el cliente espera (según `FLL - T` o porcentaje con `R`): una parte se pierde (`CVP`) y otra se atrasa (`CVA` / variable `PEND`).
3. **Perturbaciones con inercia:** Se verifica ocurrencia de perturbación (por `R` o cada $k$ períodos) y si ocurre se inicializa un contador de inercia `CI = duracion`; mientras `CI > 0`, el parámetro perturbado aplica su efecto y se hace `CI = CI - 1`.

---

### Bloque 5 — Simulación Dinámica (Diagrama de Bloques ↔ SED STELLA)
1. **Regla mecánica para pasar de SED a Diagrama de Bloques (sin pensar de más):**
   - Cada bloque con `X(t) = X(t - dt) + (IN - OUT) * dt` + `INIT X = ...` → **Rectángulo (Almacenamiento/Stock)** llamado `X`.
   - Cada nombre en `INFLOWS` → **Flecha gruesa con válvula entrando** a `X`. Cada nombre en `OUTFLOWS` → **Flecha gruesa con válvula saliendo** de `X`.
   - Cada línea suelta con círculo (`NI = 5`, `RIO = ...`, `PDEBNI = ...`) → **Círculo (Auxiliar / Constante / FDP / Resultado)**.
   - **Conectores (flechas finas):** Mirás la fórmula de CADA flujo y CADA círculo: por **cada variable que aparece a la derecha del `=`** (excepto `TIME` y `RANDOM`), dibujás una flecha fina desde esa variable hacia la que se está definiendo. ¡No te olvidás ni una flecha!
2. **Los 4 patrones de Stock "truco" que siempre aparecen en STELLA:**
   - **Contador de eventos** (ej. días por debajo de nivel): `INIT C = 0`, `INFLOW = IF cond THEN 1 ELSE 0`.
   - **Acumulador de costo/volumen:** `INIT AC = 0`, `INFLOW = monto_del_dt`.
   - **Máximo histórico** (ver Parcial A `Valor`): `INIT MAXV = 0`, `INFLOW = IF X > MAXV THEN (X - MAXV) ELSE 0`. *(¡Se le suma la DIFERENCIA para que el stock quede valiendo `X`!)*
   - **Mínimo histórico** (ver Parcial C `ALTMIN`): `INIT MINV = 9999999`, `INFLOW = IF X < MINV THEN (X - MINV) ELSE 0` *(flujo negativo que baja el stock hasta `X`!)*.
3. **Cómo agregar el "nuevo resultado" que SIEMPRE piden en el parcial/final:**
   - **Opción segura 1 (Promedio o Porcentaje):** Agregar un Stock contador `CONT` (`INIT=0`, `INFLOW = IF cond THEN 1 ELSE 0`) + un Círculo resultado `PORC = CONT * 100 / TIME` (conectando `CONT → PORC`).
   - **Opción segura 2 (Máximo/Mínimo del Stock principal):** Agregar Stock `MAX_X` (`INIT=0`, `INFLOW = IF X > MAX_X THEN X - MAX_X ELSE 0`, conectando `X → INFLOW` y `MAX_X → INFLOW`).
   - **Opción segura 3 (Costo Total):** Si ya hay `CostoAlm` y `CostoEmitir`, simplemente agregar un Círculo `CF = (CostoAlm + CostoEmitir) / TIME` (como muestra Opción 2 en [Sim Dinámica_Variables Flujo y Almacenamiento.pdf](file:///home/mateo/Desktop/repos-github/simulacion/Teoria/Dinamica/Sim%20Din%C3%A1mica_Variables%20Flujo%20y%20Almacenamiento.pdf) pág. 7, ¡sin crear un stock redundante!).
