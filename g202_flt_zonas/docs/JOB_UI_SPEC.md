# Job UI — especificaciones `g202_flt_zonas_semanal`

Guía para armar el Job en Databricks (Workflows → Create job), igual que carbono pero con fuentes VMS / GFW / puertos.

## Prerrequisitos

1. Catálogo `g202_flt_zonas` creado.
2. Datos en ADLS vía Airflow **o** `sample_data/` en Volume (si no hay sync).
3. Preferible: `g202_flt_carbono.gold.vw_intensidad_carbono` ya publicada (Data Mesh).
4. Importar `g202_flt_zonas/src/` al Workspace (incluye `setup/01_sync...` y `gold_publish/`).
5. Para el puente: External Location al contenedor `airflow` + `storage_account` + `run_date`.

---

## Primera tarea (`setup_catalog`)

| Campo | Valor |
|---|---|
| **Nombre de la tarea** | `setup_catalog` |
| **Tipo** | **Notebook** |
| **Fuente** | Workspace |
| **Ruta** | `/Users/<tu_correo>/g202_flt_zonas/src/setup/00_setup_catalog` |
| **Cómputo** | `DSAI's Cluster` |
| **Parámetros** | (vacío) |
| **Depende de** | (nada) |

Luego **Crear tarea**.

---

## Parámetros: usa valores fijos

No uses `{{job.parameters.xxx}}` salvo que hayas creado antes esos parámetros en el panel derecho del Job.

Si dejas **Parámetros vacío** en una tarea, el notebook usa sus **defaults** (también funciona).

`landing_root` solo aplica a **Bronze** (CSV en Volume). Silver/Gold leen **tablas** del catálogo.

Job params útiles para el puente:

| Nombre | Ejemplo |
|---|---|
| `storage_account` | nombre SA de Airflow |
| `run_date` | `20260718` (YYYYMMDD del DAG) |

---

## Tabla de todas las tareas

| # | Nombre tarea | Tipo | Notebook | Depende de | Cómputo | Parámetros (valores fijos) |
|---|---|---|---|---|---|---|
| 1 | `setup_catalog` | Notebook | `src/setup/00_setup_catalog` | — | DSAI Cluster | — |
| 2 | `sync_landing` | Notebook | `src/setup/01_sync_landing_from_adls` | `setup_catalog` | DSAI Cluster | `storage_account` + `run_date` |
| 3 | `bronze_vms` | Notebook | `src/bronze/10_bronze_vms` | `sync_landing` | DSAI Cluster | ver tabla Bronze abajo |
| 4 | `bronze_esfuerzo_gfw` | Notebook | `src/bronze/11_bronze_esfuerzo_gfw` | `sync_landing` | DSAI Cluster | ver tabla Bronze abajo |
| 5 | `bronze_puertos` | Notebook | `src/bronze/12_bronze_puertos` | `sync_landing` | DSAI Cluster | ver tabla Bronze abajo |
| 6 | `quality_bronze` | Notebook | `src/quality/15_quality_bronze` | los 3 bronze | DSAI Cluster | opcional: `run_id`=`manual_001` |
| 7 | `silver_posiciones` | Notebook | `src/silver/20_silver_posiciones` | `quality_bronze` | DSAI Cluster | — (o `run_id`) |
| 8 | `silver_faenas` | Notebook | `src/silver/21_silver_faenas` | `silver_posiciones` | DSAI Cluster | — |
| 9 | `silver_zona_esfuerzo` | Notebook | `src/silver/22_silver_zona_esfuerzo` | `quality_bronze` | DSAI Cluster | — |
| 10 | `silver_zona_tonelaje` | Notebook | `src/silver/23_silver_zona_tonelaje` | `silver_faenas` | DSAI Cluster | — |
| 11 | `quality_silver` | Notebook | `src/quality/25_quality_silver` | faenas + esfuerzo + tonelaje | DSAI Cluster | — |
| 12 | `build_gold` | Notebook | `src/gold/30_gold_zonas_potencial` | `quality_silver` | DSAI Cluster | — |
| 13 | `quality_gold` | Notebook | `src/quality/35_quality_gold` | `build_gold` | DSAI Cluster | — |
| 14 | `gold_publish_mv` | Notebook | `src/gold_publish/32_gold_publish_mv` | `quality_gold` | **SQL Warehouse** | — (vacío) |
| 15 | `gold_publish_vw` | Notebook | `src/gold_publish/33_gold_publish_vw` | `gold_publish_mv` | DSAI Cluster | — |
| 16 | `evidence_queries` | Notebook | `src/gold_publish/34_gold_evidence` | `gold_publish_vw` | DSAI Cluster | — |

### Parámetros Bronze (copiar tal cual)

| Tarea | `input_path` | `batch_id` | `source_file` | `run_id` |
|---|---|---|---|---|
| `bronze_vms` | `/Volumes/g202_flt_zonas/bronze/landing/vms/` | `manual_20210717` | `vms_2021_w2.csv` | `manual_001` |
| `bronze_esfuerzo_gfw` | `/Volumes/g202_flt_zonas/bronze/landing/esfuerzo_gfw/` | `manual_20210717` | `esfuerzo_gfw_2021.csv` | `manual_001` |
| `bronze_puertos` | `/Volumes/g202_flt_zonas/bronze/landing/puertos/` | `manual_20210717` | `puertos.csv` | `manual_001` |

> Cuidado con typos: `vms`, `esfuerzo_gfw`, `puertos`.

### MV (tarea 14)

| Campo | Valor |
|---|---|
| Cómputo | **SQL Warehouse** Pro/Serverless |
| Parámetros | vacío |
| Objeto | `g202_flt_zonas.gold.mv_zonas_potencial_pesca` |

---

## Grafo

```text
setup_catalog
      │
      ▼
sync_landing          ← ADLS raw/G202/flt_zonas → Volume landing
      ├─ bronze_vms ────────────┐
      ├─ bronze_esfuerzo_gfw ───┼─► quality_bronze
      └─ bronze_puertos ────────┘
            │
            ├─ silver_posiciones → silver_faenas → silver_zona_tonelaje ─┐
            └─ silver_zona_esfuerzo ─────────────────────────────────────┼─► quality_silver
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

---

## Después del Job `Succeeded`

1. Captura del Job → `docs/evidence/`.
2. Catalog Explorer: `fact_*`, `mv_*`, `vw_*`.
3. URL del Job al README:

```text
https://adb-1703116329100891.11.azuredatabricks.net/jobs/<JOB_ID>
```
