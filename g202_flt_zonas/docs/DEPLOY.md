# Deploy — g202_flt_zonas_semanal

## Prerrequisitos

1. Catálogo `g202_flt_zonas` status `created`.
2. Preferible: `g202_flt_carbono.gold.vw_intensidad_carbono` ya publicada (Mesh).
3. Acceso writer/admin del grupo.

## Bundle

```bash
databricks auth login --host https://adb-1703116329100891.11.azuredatabricks.net
cd g202_flt_zonas
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev g202_flt_zonas_semanal
```

## UI

1. Importar `src/` al Workspace.
2. Crear Job `g202_flt_zonas_semanal` según `resources/flt_zonas_job.yml` / `docs/JOB_UI_SPEC.md`.
3. Cadena preferida: Airflow → ADLS → tarea `sync_landing` → Volume → Bronze.
   (Alternativa: subir `sample_data/` al Volume a mano.)
4. Run → `Succeeded` (params `storage_account` + `run_date` en sync).

## Grafo

```text
setup → sync_landing (ADLS → Volume)
  ├─ bronze_vms
  ├─ bronze_esfuerzo_gfw
  └─ bronze_puertos
        └─ quality_bronze
              ├─ silver_posiciones → silver_faenas → silver_zona_tonelaje
              └─ silver_zona_esfuerzo
                    └─ quality_silver → build_gold (30) → quality_gold (35)
                          → gold_publish_mv (32, SQL Warehouse)
                          → gold_publish_vw (33) → evidence (34)
```

Cadena: **Airflow → ADLS Raw → sync_landing → Volume → Bronze**.

En Catalog Explorer (`g202_flt_zonas.gold`) deben verse: `fact_zonas_potencial_pesca`, `mv_zonas_potencial_pesca`, `vw_zonas_potencial_pesca`.

> Notebooks de publicación en `src/gold_publish/`.  
> `32_gold_publish_mv` = SQL Warehouse Pro/Serverless. `33_gold_publish_vw` = cluster OK.

