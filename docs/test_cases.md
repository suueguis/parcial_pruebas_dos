# Tabla de Casos de Prueba - RecargaYa S.A.S.

## Campo analizado: `monto` (amount)

---

## 1. Partición de Equivalencia

| ID  | Clase                        | Rango                       | Descripción                              | Válida |
|-----|------------------------------|-----------------------------|------------------------------------------|--------|
| CP1 | Inválida inferior            | monto < 1.000               | Recarga por debajo del mínimo permitido  | No     |
| CP2 | Válida sin bono              | 1.000 <= monto < 10.000     | Recarga válida sin bonificación          | Sí     |
| CP3 | Válida con bono medio (10%)  | 10.000 <= monto < 30.000    | Recarga válida con 10% de bono           | Sí     |
| CP4 | Válida con bono alto (25%)   | 30.000 <= monto <= 50.000   | Recarga válida con 25% de bono           | Sí     |
| CP5 | Inválida superior            | monto > 50.000              | Recarga por encima del máximo permitido  | No     |

**Regla adicional (tipo de usuario):**

| ID  | Clase                | Condición          | Efecto                                   |
|-----|----------------------|--------------------|------------------------------------------|
| CU1 | Usuario estándar     | is_premium = False | Sin bonificación adicional               |
| CU2 | Usuario premium      | is_premium = True  | +5% adicional sobre cualquier bono base  |

---

## 2. Análisis de Valores Límite (BVA)

| ID   | Monto   | Tipo       | Resultado Esperado          | Bono Base | Bono Premium | Bono Total | Valor Final  | Técnica   |
|------|---------|------------|-----------------------------|-----------|--------------|------------|--------------|-----------|
| BV01 | 999     | estándar   | RECHAZADO (ValueError)      | -         | -            | -          | -            | LI mín    |
| BV02 | 1.000   | estándar   | Aceptado, sin bono          | 0%        | 0%           | 0%         | 1.000        | LS mín    |
| BV03 | 1.001   | estándar   | Aceptado, sin bono          | 0%        | 0%           | 0%         | 1.001        | LI CP2    |
| BV04 | 9.999   | estándar   | Aceptado, sin bono          | 0%        | 0%           | 0%         | 9.999        | LS CP2    |
| BV05 | 10.000  | estándar   | Aceptado, bono 10%          | 10%       | 0%           | 10%        | 11.000       | LI CP3    |
| BV06 | 10.001  | estándar   | Aceptado, bono 10%          | 10%       | 0%           | 10%        | 11.001,1     | LS CP3    |
| BV07 | 29.999  | estándar   | Aceptado, bono 10%          | 10%       | 0%           | 10%        | 32.998,9     | LS CP3    |
| BV08 | 30.000  | estándar   | Aceptado, bono 25%          | 25%       | 0%           | 25%        | 37.500       | LI CP4    |
| BV09 | 30.001  | estándar   | Aceptado, bono 25%          | 25%       | 0%           | 25%        | 37.501,25    | LS CP4    |
| BV10 | 49.999  | estándar   | Aceptado, bono 25%          | 25%       | 0%           | 25%        | 62.498,75    | LS CP4-1  |
| BV11 | 50.000  | estándar   | Aceptado, bono 25%          | 25%       | 0%           | 25%        | 62.500       | LS máx    |
| BV12 | 50.001  | estándar   | RECHAZADO (ValueError)      | -         | -            | -          | -            | LI máx    |
| BV13 | 1.000   | premium    | Aceptado, solo bono premium | 0%        | 5%           | 5%         | 1.050        | Mín+prem  |
| BV14 | 10.000  | premium    | Aceptado, bono 10%+5%       | 10%       | 5%           | 15%        | 11.500       | CP3+prem  |
| BV15 | 30.000  | premium    | Aceptado, bono 25%+5%       | 25%       | 5%           | 30%        | 39.000       | CP4+prem  |
| BV16 | 50.000  | premium    | Aceptado, bono 25%+5%       | 25%       | 5%           | 30%        | 65.000       | Máx+prem  |

> **LI** = Límite Inferior | **LS** = Límite Superior | **CP** = Clase de Partición | **prem** = premium

---

## 3. Resumen de Fórmula de Cálculo

```
valor_final = monto + (monto * porcentaje_total / 100)

donde:
    bono_base     = 0%  si monto < 10.000
                  = 10% si 10.000 <= monto < 30.000
                  = 25% si monto >= 30.000
    bono_premium  = 5%  si is_premium else 0%
    porcentaje_total = bono_base + bono_premium
```
