# g202 — Data Product `flt_zonas`

Potencial de zonas de pesca para decidir zarpe de la siguiente semana.

| Campo | Valor |
|---|---|
| Grupo | g202 |
| Catálogo UC | `g202_flt_zonas` |
| Leader | david.gonzales@utec.edu.pe |
| Job | `g202_flt_zonas_semanal` |
| Depende de | `g202_flt_carbono.gold.vw_intensidad_carbono` |

## Pregunta de negocio

> ¿A qué zona conviene zarpar la siguiente semana considerando rendimiento, distancia e intensidad histórica de combustible?

## Grano

`zona_id + semana_iso` (+ `anio`)

## Indicadores Gold

- `horas_pesca`
- `toneladas_zona`
- `cpue_t_hora`
- `km_desde_puerto`
- `fui_kg_t_zona` (desde Gold de carbono, no Silver)
- `score_potencial` = `100 * (0.60*norm(cpue) - 0.20*norm(dist) - 0.20*norm(fui))`

## 1. Solicitar catálogo

En `data_product_request/submit_request`:

```python
group   = "g202"
leader  = "david.gonzales@utec.edu.pe"
members = "gian.quiroz@utec.edu.pe, pedro.casaverde@utec.edu.pe, sherly.salazar@utec.edu.pe"
data_products = [
    ("flt", "flota_pesquera", "carbono"),
    ("flt", "flota_pesquera", "zonas"),
]
```

Catálogo esperado: `g202_flt_zonas`.

## 2. Datos de muestra

Subir `sample_data/` a:

```text
/Volumes/g202_flt_zonas/bronze/landing/vms/
/Volumes/g202_flt_zonas/bronze/landing/esfuerzo_gfw/
/Volumes/g202_flt_zonas/bronze/landing/puertos/
```

## 3. Deploy

Ver [`docs/DEPLOY.md`](docs/DEPLOY.md). Requiere que `flt_carbono` Gold exista (o el score marcará `sin_fui_carbono`).

## 4. Airflow

DAG: `../dsai-de-airflow/dags/g202_flt_zonas_ingesta.py`  
Landing ADLS: `raw/airflow2/G202/{vms|esfuerzo_gfw|puertos}/YYYY/MM/DD/`

## Interfaz pública

```sql
SELECT * FROM g202_flt_zonas.gold.vw_zonas_potencial_pesca
ORDER BY score_potencial DESC;
```

Objetos Gold: `fact_zonas_potencial_pesca` (tabla), `mv_zonas_potencial_pesca` (MV), `vw_zonas_potencial_pesca` (vista pública).
