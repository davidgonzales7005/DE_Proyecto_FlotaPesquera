# Evidencias de entrega — g202

Guardar aquí las capturas tras la corrida exitosa en Databricks:

| Archivo | Contenido |
|---|---|
| 01_workflow_success.png | Workflow `g202_flt_carbono_mensual` en `Succeeded` |
| 02_catalog_structure.png | Catalog Explorer: bronze/silver/gold |
| 03_gold_table.png | Tabla `fact_intensidad_carbono` + MV `mv_*` + View `vw_*` |
| 04_data_dictionary.png | Comentarios de columnas |
| 05_lineage.png | Linaje Bronze → Silver → Gold |
| 06_quality_results.png | `ctl_quality_results` |
| 07_contract.png | `contracts/flt_carbono.yaml` o vista en repo |
| 08_query_business_result.png | Query FUI propia vs tercera |
| 09_failed_quality_test.png | Prueba con mes=13 bloqueando Gold |
| 10_repository_release.png | Tag/release del repo |

## URL del Workflow

Pegar aquí tras el deploy:

```text
https://adb-1703116329100891.11.azuredatabricks.net/jobs/<JOB_ID>
```

## Checklist captura obligatoria

- [ ] Nombre del Workflow visible
- [ ] Estado `Succeeded`
- [ ] Fecha y duración
- [ ] Todas las tareas
- [ ] Quality antes de Gold
- [ ] Publish al final (`32` MV → `33` VW → `34` evidence en `gold_publish/`)
