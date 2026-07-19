# Arquitectura — g202 `flt_carbono`

```text
FUENTES (CSV)
    │
    ▼
Airflow DAG g202_flt_carbono_ingesta
    │ detect → validate → upload → register_batch
    │ → trigger_databricks → monitor → notify
    ▼
ADLS: raw/airflow2/G202/<fuente>/YYYY/MM/DD/
    │
    ▼
Databricks Workflow g202_flt_carbono_mensual
    ├── setup (ctl tables + volume)
    ├── sync_landing (ADLS raw/G202 → Volume landing)
    ├── bronze (raw_* + metadata + MERGE)
    ├── quality_bronze
    ├── silver (slv_* + flags)
    ├── quality_silver
    ├── gold (fact_intensidad_carbono)
    ├── quality_gold (bloquea publicación)
    ├── gold_publish/32 (mv_intensidad_carbono — SQL Warehouse)
    ├── gold_publish/33 (vw_intensidad_carbono + tags)
    └── gold_publish/34 evidence_queries
    ▼
Unity Catalog g202_flt_carbono
    └── consumidores solo leen gold.vw_intensidad_carbono
```

## Data Mesh (evidencia)

| Principio | Evidencia |
|---|---|
| Domain ownership | Catálogo `g202_flt_carbono`, owner Gerencia de Flota, steward g202 |
| Data as a product | Contrato YAML, SLO, grano, consumidores |
| Self-serve platform | Bundle `databricks.yml`, workflow parametrizado, tablas ctl_* |
| Federated governance | Tags, grupos admin/writer/reader, calidad crítica |

## Grupos UC

- `g202_flt_carbono_admin` → david.gonzales@utec.edu.pe
- `g202_flt_carbono_writer` → compañeros
- `g202_flt_carbono_reader` → utec-de
