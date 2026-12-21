# Scripts KhiCAS para Casio fx-CG50 — Simulación (UTN FRBA)

Todos los archivos son **independientes** y pesan **menos que `simplex.py` (< 4.5 KB)** para evitar el error `parse string too long` en KhiCAS.

| Archivo | Tamaño | Para qué sirve | Comandos |
| :--- | :---: | :--- | :--- |
| `fdp.py` | ~4.4 KB | **Cualquier f.d.p. con fórmula:** halla constante `k`/`a` (en `f(x)` o límite), decide Inversa vs Rechazo según cátedra, devuelve $F(x)$ y $X(R)$ o $M$ y eficiencia. | `sfdp` |
| `lin.py` | ~1.7 KB | **Lineal por ordenadas / punto / uniforme:** instantáneo, devuelve `f(a)`, `f(b)`, `f(x)`, `F(x)`, cuadrado completado (`CC`) y $X(R)$. | `slineal`, `spunto` |
| `part.py` | ~2.7 KB | **Función partida (por tramos)** → Rechazo (`M` global y eficiencia) + **envolvente $M(x)$**. | `spart`, `senv` |
| `rng.py` | ~0.8 KB | Congruencial y cuadrados medios (opcional). | `scong`, `scmed` |

> **Tips rápidos en KhiCAS:**
> * Dejá KhiCAS en **Radianes** (para trigonométricas como `cos(x)`).
> * Si antes asignaste `x`, `k`, `a` o `R` como número, corré `purge(x,k,a,R)`.

---

## 1. `lin.py` (~1.7 KB) — Lineales por ordenadas, punto o uniforme
* **`ord(150) = doble ord(250)` (Parcial A):** `slineal(150, 250, 2, 1)`
* **`f(35) = 3 * f(15)` (Guía Ej. 2):** `slineal(15, 35, 1, 3)`
* **`f(20) = 2 * f(10)` (Guía Ej. 1):** `slineal(10, 20, 1, 2)`
* **Triangular con $f(a)=0$:** `slineal(a, b, 0, 1)`
* **Equiprobable (uniforme):** `slineal(0, 10)`
* **Lineal con un punto dado (Guía Ej. 10, $f(2)=0.2$ en $[2,6]$):** `spunto(2, 6, 2, 1/5)`

Salida: `MET` (`INV_L` o `INV_U`), `fa_fb`, `fx`, `Fx`, `CC` (completar cuadrados), `XR` ($X(R)$) y `CHK` (`[X(0), X(0.5), X(1)]`).

---

## 2. `fdp.py` (~4.4 KB) — Cualquier f.d.p. con fórmula
* **Cuadrática $k_c = 0$ → Inversa cúbica (Parcial B):** `sfdp((x-3)^2/k, 0, 6)`
* **Cuadrática $k_c \neq 0$ SIN límites → Auto-raíces + Rechazo (Guía Ej. 7 y 8):** `sfdp((4-(x-4)^2)/k)`
* **Asintótica / Racional (Parcial C):** `sfdp(a/(9*x^2), 1, 10)`
* **Incógnita en el límite (Parcial D):** `sfdp(cos(x), 0, k)`
* **Exponencial en $[0, +\infty)$:** `sfdp(k*exp(-2*x), 0, infinity)`
* **Lineal con parámetro:** `sfdp(m*x+1/4, 0, 2)`

Salida según el método elegido por criterio de cátedra:
* **Inversa (`INV_U` / `INV_L` / `INV_C` / `INV_G`):** `DOM`, `K`, `fx`, `CC`/`CAN`, `Fx`, `XR`, `CHK`.
* **Rechazo (`RECH_C` / `RECH_G`):** `DOM`, `K`, `fx`, `CAN`, `xM = [x_max, M]`, `EF = [e, %]`, `x1`, `y1`.

---

## 3. `part.py` (~2.7 KB) — Función partida y Envolvente
* **Función partida (por tramos) → Rechazo:** `spart([[k*x, 0, 2], [k*(4-x), 2, 4]])`
* **Eficiencia con envolvente $M(x)$ o cota $M$:** `senv(f, a, b, Mx)` → devuelve `AREA_M`, `EF` y `gx_ENV = M(x)/AREA_M`.

---

## 4. `rng.py` (~0.8 KB) — Pseudoaleatorios
* **Congruencial:** `scong(x0, a, c, m, n)` (ej. `scong(7, 5, 3, 16, 8)`)
* **Cuadrados medios:** `scmed(x0, n, d)` (ej. `scmed(3456, 8)`)
