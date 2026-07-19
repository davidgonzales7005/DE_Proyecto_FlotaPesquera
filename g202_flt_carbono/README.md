# g202 — Data Product `flt_carbono`

Intensidad de combustible (FUI) por embarcación y mes para flota pesquera.

| Campo | Valor |
|---|---|
| Grupo | g202 |
| Catálogo UC | `g202_flt_carbono` |
| Leader | david.gonzales@utec.edu.pe |
| Members | gian.quiroz / pedro.casaverde / sherly.salazar @utec.edu.pe |
| Workspace | https://adb-1703116329100891.11.azuredatabricks.net |
| Job | `g202_flt_carbono_mensual` |
| Airflow DAG | `g202_flt_carbono_ingesta` |

## Historia del producto

> Flota Pesquera produce un Data Product mensual que integra consumo, descargas y maestro de embarcaciones. Las fuentes ingresan a Bronze con trazabilidad e idempotencia. Silver normaliza unidades, nombres y claves, y conserva defectos mediante flags. Gold publica la intensidad de combustible por tonelada con cobertura explícita. Las reglas críticas detienen la publicación. Los consumidores acceden solo a `gold.vw_intensidad_carbono`.

## 1. Solicitar catálogo (obligatorio)

En el workspace del curso abrir `data_product_request/submit_request` y ejecutar:

```python
group   = "g202"
leader  = "david.gonzales@utec.edu.pe"
members = "gian.quiroz@utec.edu.pe, pedro.casaverde@utec.edu.pe, sherly.salazar@utec.edu.pe"
data_products = [
    ("flt", "flota_pesquera", "carbono"),
    ("flt", "flota_pesquera", "zonas"),  # extensión: ver ../g202_flt_zonas/
]
```

Verificar status `created` en `data_platform.admin.dataproduct_requests`.
Catálogos: `g202_flt_carbono` y `g202_flt_zonas`.

Copia de apoyo: [`notebooks/00_submit_dataproduct_request.ipynb`](notebooks/00_submit_dataproduct_request.ipynb)

## 2. Cargar datos de muestra al Volume

Tras crear el catálogo, subir CSVs de [`sample_data/`](sample_data/) a:

```text
/Volumes/g202_flt_carbono/bronze/landing/consumo/
/Volumes/g202_flt_carbono/bronze/landing/descargas/
/Volumes/g202_flt_carbono/bronze/landing/embarcaciones/
```

## 3. Desplegar Workflow Databricks

```bash
cd g202_flt_carbono
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev g202_flt_carbono_mensual
```

Alternativa: importar notebooks de `src/` al workspace y crear el Job desde la UI siguiendo [`resources/flt_carbono_job.yml`](resources/flt_carbono_job.yml).

Instrucciones detalladas: [`docs/DEPLOY.md`](docs/DEPLOY.md)

## 4. Airflow (después de que el Job funcione)

DAG añadido en el repo del curso (sin modificar templates/compose):

- [`../dsai-de-airflow/dags/g202_flt_carbono_ingesta.py`](../dsai-de-airflow/dags/g202_flt_carbono_ingesta.py)
- Datos: `../dsai-de-airflow/data/flt_carbono/`

Variables Airflow necesarias:

| Variable | Ejemplo |
|---|---|
| `DATABRICKS_HOST` | `https://adb-1703116329100891.11.azuredatabricks.net` |
| `DATABRICKS_TOKEN` | PAT del usuario |
| `DATABRICKS_JOB_ID` | ID numérico del job |
| `DATABRICKS_LANDING_ROOT` | `/Volumes/g202_flt_carbono/bronze/landing` |

Landing ADLS: `raw/airflow2/G202/<fuente>/YYYY/MM/DD/`

## 5. Tests locales

```bash
pip install -r requirements-dev.txt
pytest tests/ -q
```

## 6. Evidencias

Checklist y placeholders en [`docs/evidence/`](docs/evidence/).

## Estructura

```text
g202_flt_carbono/
├── contracts/flt_carbono.yaml
├── config/
├── resources/flt_carbono_job.yml
├── src/{setup,bronze,silver,gold,gold_publish,quality,common}
├── sample_data/
├── tests/
└── docs/
```

## Interfaz pública

```sql
SELECT * FROM g202_flt_carbono.gold.vw_intensidad_carbono;
```

Objetos Gold: `fact_intensidad_carbono` (tabla), `mv_intensidad_carbono` (MV), `vw_intensidad_carbono` (vista pública).

No consumir `bronze.*` ni `silver.*` desde otros Data Products.
