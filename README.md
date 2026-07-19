# Proyecto g202 — Flota Pesquera (Data Engineering)

Grupo **g202** · Leader: david.gonzales@utec.edu.pe  
Workspace: https://adb-1703116329100891.11.azuredatabricks.net

## Qué revisar (entregable)

| Carpeta / archivo | Contenido |
|---|---|
| [`g202_flt_carbono/`](g202_flt_carbono/) | Data Product intensidad de combustible (FUI) |
| [`g202_flt_zonas/`](g202_flt_zonas/) | Data Product potencial de zonas de pesca |
| [`dsai-de-airflow/dags/`](dsai-de-airflow/dags/) | DAGs de ingesta Raw → ADLS (`g202_flt_*_ingesta`) |
| [`DOCUMENTACION_TECNICA.md`](DOCUMENTACION_TECNICA.md) | Resumen técnico, arquitectura y checklist |

Cada data product incluye: `src/` (pipeline medallion), `contracts/`, `docs/`, `sample_data/`, `resources/` (Job) y `tests/`.

## Orden de lectura sugerido

1. Este README + [`DOCUMENTACION_TECNICA.md`](DOCUMENTACION_TECNICA.md)
2. `g202_flt_carbono/README.md` → `docs/architecture.md` → `contracts/flt_carbono.yaml`
3. `g202_flt_zonas/README.md` → `docs/architecture.md` → `contracts/flt_zonas.yaml`
4. DAGs en `dsai-de-airflow/dags/`

## Nota

La carpeta `_archivo_local/` (si aparece en el disco) es material de respaldo local y **no forma parte del entregable**; está excluida de Git.
