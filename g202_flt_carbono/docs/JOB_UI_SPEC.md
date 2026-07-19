# Job UI — especificaciones `g202_flt_carbono_mensual`

Guía para armar el Job en Databricks (Workflows → Create job).

## Pantalla de la primera tarea (`setup_catalog`)

En la UI que estás viendo, marca:

| Campo | Valor |
|---|---|
| **Nombre de la tarea** | `setup_catalog` |
| **Tipo** | **Notebook** (no SQL, no Python wheel) |
| **Fuente** | Workspace |
| **Ruta** | Tu notebook del Data Product, p. ej. `/Users/<tu_correo>/g202_flt_carbono/src/setup/00_setup_catalog` — **no** uses uno de `recetas/` salvo que sea una copia tuya actualizada |
| **Cómputo** | `DSAI's Cluster` (o el cluster del curso) |
| **Parámetros** | (vacío) |
| **Depende de** | (nada — es la primera) |

Luego pulsa **Crear tarea**.

---

## Parámetros del Job (panel derecho)

Antes o después de crear tareas, en **Parámetros del trabajo** añade:

| Nombre | Valor por defecto |
|---|---|
| `landing_root` | `/Volumes/g202_flt_carbono/bronze/landing` |
| `run_id` | `manual_001` |
| `batch_id` | `manual_20210717` |
| `total_galones_control` | (vacío) |
| `storage_account` | *(nombre Storage Account de Airflow)* |
| `run_date` | `YYYYMMDD` de la corrida del DAG (ej. `20260718`) |

Nombre del Job: `g202_flt_carbono_mensual`.  
Programación: **Ninguno** (manual) hasta validar.

> **Puente ADLS:** la tarea `sync_landing` copia `raw/G202/flt_carbono/...` → Volume `landing/`. Requiere External Location al contenedor `airflow`.

---

## Tabla de todas las tareas

Ajusta la **Ruta** al path real de tu Workspace (misma carpeta donde importaste `src/`).

| # | Nombre tarea | Tipo | Notebook (ruta relativa) | Depende de | Cómputo | Parámetros de la tarea |
|---|---|---|---|---|---|---|
| 1 | `setup_catalog` | Notebook | `src/setup/00_setup_catalog` | — | DSAI Cluster | — |
| 2 | `sync_landing` | Notebook | `src/setup/01_sync_landing_from_adls` | `setup_catalog` | DSAI Cluster | `storage_account` + `run_date` (fijos o job params) |
| 3 | `bronze_consumo` | Notebook | `src/bronze/10_bronze_consumo` | `sync_landing` | DSAI Cluster | ver Bronze abajo |
| 4 | `bronze_descargas` | Notebook | `src/bronze/11_bronze_descargas` | `sync_landing` | DSAI Cluster | ver Bronze abajo |
| 5 | `bronze_embarcaciones` | Notebook | `src/bronze/12_bronze_embarcaciones` | `sync_landing` | DSAI Cluster | ver Bronze abajo |
| 6 | `quality_bronze` | Notebook | `src/quality/15_quality_bronze` | los 3 bronze | DSAI Cluster | `run_id` |
| 7 | `silver_embarcaciones` | Notebook | `src/silver/22_silver_embarcaciones` | `quality_bronze` | DSAI Cluster | `run_id` |
| 8 | `silver_consumo` | Notebook | `src/silver/20_silver_consumo` | `silver_embarcaciones` | DSAI Cluster | `run_id` |
| 9 | `silver_descargas` | Notebook | `src/silver/21_silver_descargas` | `silver_embarcaciones` | DSAI Cluster | `run_id` |
| 10 | `quality_silver` | Notebook | `src/quality/25_quality_silver` | consumo + descargas | DSAI Cluster | `run_id` |
| 11 | `build_gold` | Notebook | `src/gold/30_gold_intensidad_carbono` | `quality_silver` | DSAI Cluster | `run_id` |
| 12 | `quality_gold` | Notebook | `src/quality/35_quality_gold` | `build_gold` | DSAI Cluster | `run_id` · `total_galones_control` |
| 13 | `gold_publish_mv` | Notebook | `src/gold_publish/32_gold_publish_mv` | `quality_gold` | **SQL Warehouse** | — |
| 14 | `gold_publish_vw` | Notebook | `src/gold_publish/33_gold_publish_vw` | `gold_publish_mv` | DSAI Cluster | — |
| 15 | `evidence_queries` | Notebook | `src/gold_publish/34_gold_evidence` | `gold_publish_vw` | DSAI Cluster | — |

### Parámetros Bronze (valores fijos recomendados)

| Tarea | `input_path` | `batch_id` | `source_file` | `run_id` |
|---|---|---|---|---|
| consumo | `/Volumes/g202_flt_carbono/bronze/landing/consumo/` | `manual_20210717` | `consumo_ep_2021.csv` | `manual_001` |
| descargas | `.../landing/descargas/` | `manual_20210717` | `descargas_2021.csv` | `manual_001` |
| embarcaciones | `.../landing/embarcaciones/` | `manual_20210717` | `embarcaciones_maestro.csv` | `manual_001` |

### sync_landing

| Clave | Valor |
|---|---|
| `storage_account` | nombre SA (sin secretos) |
| `run_date` | `YYYYMMDD` del DAG Airflow |
| `overwrite` | `true` |

### Notas rápidas

- Bronze **3–5** dependen de `sync_landing` (no solo de setup).
- **Solo** `gold_publish_mv` usa **SQL Warehouse**.
- Tipo siempre **Notebook**.
- Tras crear la primera: **Add task** → **Depende de**.

### Grafo

```text
setup_catalog
      │
      ▼
sync_landing          ← ADLS raw/G202 → Volume landing
      ├─ bronze_consumo ────────┐
      ├─ bronze_descargas ──────┼─► quality_bronze
      └─ bronze_embarcaciones ──┘         │
                                          ▼
                               silver_embarcaciones
                                    ├─ silver_consumo ──┐
                                    └─ silver_descargas ┴─► quality_silver
                                                              │
                                                              ▼
                                                         build_gold
                                                              │
                                                              ▼
                                                        quality_gold
                                                              │
                                                              ▼
                                              gold_publish_mv (Warehouse)
                                                              │
                                                              ▼
                                                        gold_publish_vw
                                                              │
                                                              ▼
                                                       evidence_queries
```
