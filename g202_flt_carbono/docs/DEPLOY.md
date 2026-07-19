# Deploy Workflow — g202_flt_carbono_mensual

## Prerrequisitos

1. Catálogo `g202_flt_carbono` en status `created`.
2. Usuario en grupo `g202_flt_carbono_admin` o `_writer`.
3. Databricks CLI autenticada contra el workspace del curso.

## Opción A — Bundle (recomendada)

```bash
databricks auth login --host https://adb-1703116329100891.11.azuredatabricks.net
cd g202_flt_carbono
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev g202_flt_carbono_mensual
```

## Opción B — UI

1. Importar la carpeta `src/` al Workspace (Repos. `/Users/david.gonzales@utec.edu.pe/g202_flt_carbono`).
2. Workflows → Create Job → nombre `g202_flt_carbono_mensual`.
3. Crear tareas en este orden de dependencias:

```text
setup_catalog
      │
      ▼
sync_landing              ← ADLS raw/G202 → Volume landing
      │                     (01_sync_landing_from_adls)
      ├──────────────┬────────────────────┐
      ▼              ▼                    ▼
bronze_consumo  bronze_descargas  bronze_embarcaciones
      └──────────────┴────────────────────┘
                     │
                     ▼
              quality_bronze
                     │
                     ▼
          silver_embarcaciones
                     │
            ┌────────┴────────┐
            ▼                 ▼
     silver_consumo    silver_descargas
            └────────┬────────┘
                     ▼
              quality_silver
                     │
                     ▼
                 build_gold
                     │
                     ▼
                quality_gold
                     │
                     ▼
             gold_publish_mv   ← SQL Warehouse Pro/Serverless (`src/gold_publish/32_...`)
                     │
                     ▼
             gold_publish_vw   ← cluster OK (`src/gold_publish/33_...`)
                     │
                     ▼
             evidence_queries  (`src/gold_publish/34_...`)
```

Cadena de datos: **Airflow → ADLS Raw → sync_landing → Volume → Bronze**.
Parámetros del sync: `storage_account`, `run_date` (YYYYMMDD del DAG).

4. Parámetros del job: `run_id`, `batch_id`, `landing_root`, `total_galones_control`.
5. Retries: 2 / intervalo 5 min / timeout 30 min / max concurrent 1.
6. Schedule académico: Manual hasta validar.

> **MV:** `32_gold_publish_mv` requiere SQL Warehouse Pro/Serverless (no DSAI Cluster).  
> **VW:** `33_gold_publish_vw` puede correr en cluster.  
> **Orden real:** `30` fact → `35` quality_gold → `32` MV → `33` VW → `34` evidence.

## Validación

1. Subir `sample_data/` al Volume landing.
2. Run Job → estado `Succeeded` (o MV manual en SQL Editor + Job desde VW).
3. Consulta de aceptación en `33_gold_publish_vw.ipynb` → `product_status = READY`.
4. En Catalog Explorer verificar: `fact_*`, `mv_*`, `vw_*` en `g202_flt_carbono.gold`.
5. Guardar captura en `docs/evidence/01_workflow_success.png`.
6. Copiar URL del job al README.

## Prueba de bloqueo (calidad)

1. Correr pipeline OK y anotar `processed_at` de Gold.
2. Introducir CSV de consumo con `mes=13`.
3. Reejecutar → `quality_silver` debe fallar; Gold no debe cambiar.
4. Capturar evidencia `09_failed_quality_test.png`.
5. Restaurar datos y reejecutar OK.
