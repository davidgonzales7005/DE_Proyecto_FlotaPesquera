# Documentación técnica — Proyecto g202 (Flota Pesquera)

Resumen de **qué se construyó**, **dónde está** y **estado actual** (julio 2026).

Grupo: **g202** · Workspace: `https://adb-1703116329100891.11.azuredatabricks.net`  
Leader: david.gonzales@utec.edu.pe

---

## 1. Data Products entregados

| ID | Catálogo UC | Job Databricks | Pregunta de negocio |
|---|---|---|---|
| `flt_carbono` | `g202_flt_carbono` | `g202_flt_carbono_mensual` | Intensidad de combustible (FUI) por embarcación y mes |
| `flt_zonas` | `g202_flt_zonas` | `g202_flt_zonas_semanal` | Potencial de zonas de pesca (score) para zarpe |

Carpetas del repo:

- [`g202_flt_carbono/`](g202_flt_carbono/)
- [`g202_flt_zonas/`](g202_flt_zonas/)
- Airflow: `dsai-de-airflow/dags/g202_flt_carbono_ingesta.py`, `g202_flt_zonas_ingesta.py`

---

## 2. Estado de ejecución (Databricks)

| Producto | Pipeline manual | Job UI | MV | VW | Notas |
|---|---|---|---|---|---|
| **flt_carbono** | Sí (Bronze→Gold) | **Succeeded** | Creada (SQL Warehouse) | Sí (Job) | Capturar URL + evidencias |
| **flt_zonas** | Pendiente / en curso | Armar con `docs/JOB_UI_SPEC.md` | Mismo patrón Warehouse | Tras MV | Depende de VW de carbono |

---

## 3. Arquitectura medallion (ambos)

```text
Airflow DAG → ADLS Raw (airflow/raw/G202/...)
    → sync_landing (01_sync_landing_from_adls)  ← puente
    → Volume UC bronze.landing
    → Bronze (raw_* + trazabilidad + MERGE)
    → quality_bronze
    → Silver (slv_* + flags)
    → quality_silver
    → Gold fact_* (PySpark / Delta)
    → quality_gold  (bloquea publicación si CRITICAL)
    → gold_publish MV (SQL Warehouse) + VW (cluster) + evidence
```

**Puente ADLS→Bronze:** notebooks `src/setup/01_sync_landing_from_adls.ipynb` (ambos productos).  
Copia `abfss://airflow@<SA>.dfs.core.windows.net/raw/G202/...` → `/Volumes/.../bronze/landing/`.  
Requiere External Location al contenedor `airflow` (sin secretos en el notebook).

### Objetos Gold — carbono

| Objeto | Tipo | Rol |
|---|---|---|
| `gold.fact_intensidad_carbono` | Tabla Delta | Cálculo FUI |
| `gold.mv_intensidad_carbono` | Materialized View | Persistencia (Warehouse) |
| `gold.vw_intensidad_carbono` | View | Interfaz pública / contrato |

### Objetos Gold — zonas

| Objeto | Tipo | Rol |
|---|---|---|
| `gold.fact_zonas_potencial_pesca` | Tabla Delta | Score potencial |
| `gold.mv_zonas_potencial_pesca` | Materialized View | Persistencia (Warehouse) |
| `gold.vw_zonas_potencial_pesca` | View | Interfaz pública / contrato |

**Data Mesh:** zonas consume **solo** `g202_flt_carbono.gold.vw_intensidad_carbono` (no Bronze/Silver de carbono).

**Limitación UC:** `CREATE MATERIALIZED VIEW` requiere SQL Warehouse Pro/Serverless; no DSAI Cluster.

---

## 4. Estructura de notebooks (por producto)

```text
src/
  setup/00_setup_catalog.ipynb
  bronze/10–12_*.ipynb
  quality/15_quality_bronze.ipynb
  silver/20–2x_*.ipynb
  quality/25_quality_silver.ipynb
  gold/30_gold_*.ipynb                 ← fact_*
  quality/35_quality_gold.ipynb
  gold_publish/
    32_gold_publish_mv.ipynb           ← Warehouse
    33_gold_publish_vw.ipynb           ← Cluster
    34_gold_evidence.ipynb
  common/                              ← helpers metadata / merge
```

---

## 5. Índice de documentos técnicos (leer en este orden)

### Carbono (`g202_flt_carbono/`)

| Documento | Contenido |
|---|---|
| [README.md](g202_flt_carbono/README.md) | Producto, historia, setup, interfaz pública |
| [docs/architecture.md](g202_flt_carbono/docs/architecture.md) | Flujo Airflow + Databricks + Mesh |
| [contracts/flt_carbono.yaml](g202_flt_carbono/contracts/flt_carbono.yaml) | Contrato: outputs, grano, SLO, consumidores |
| [docs/data_dictionary.md](g202_flt_carbono/docs/data_dictionary.md) | Columnas Gold / significado |
| [docs/source_mapping.md](g202_flt_carbono/docs/source_mapping.md) | Mapeo fuentes → tablas |
| [docs/DEPLOY.md](g202_flt_carbono/docs/DEPLOY.md) | Deploy bundle / UI |
| [docs/JOB_UI_SPEC.md](g202_flt_carbono/docs/JOB_UI_SPEC.md) | Cómo armar el Job en la UI |
| [resources/flt_carbono_job.yml](g202_flt_carbono/resources/flt_carbono_job.yml) | Definición formal del Job |
| [config/parameters.yaml](g202_flt_carbono/config/parameters.yaml) | Factores (galón, densidad, etc.) |
| [docs/evidence/README.md](g202_flt_carbono/docs/evidence/README.md) | Checklist de capturas |

### Zonas (`g202_flt_zonas/`)

| Documento | Contenido |
|---|---|
| [README.md](g202_flt_zonas/README.md) | Producto, score, dependencia Mesh |
| [docs/architecture.md](g202_flt_zonas/docs/architecture.md) | Flujo + definiciones V1 (faena, zona, score) |
| [contracts/flt_zonas.yaml](g202_flt_zonas/contracts/flt_zonas.yaml) | Contrato |
| [docs/data_dictionary.md](g202_flt_zonas/docs/data_dictionary.md) | Columnas Gold |
| [docs/source_mapping.md](g202_flt_zonas/docs/source_mapping.md) | VMS / GFW / puertos |
| [docs/DEPLOY.md](g202_flt_zonas/docs/DEPLOY.md) | Deploy |
| [docs/JOB_UI_SPEC.md](g202_flt_zonas/docs/JOB_UI_SPEC.md) | Job UI (valores fijos Bronze) |
| [resources/flt_zonas_job.yml](g202_flt_zonas/resources/flt_zonas_job.yml) | Job YAML |
| [docs/evidence/README.md](g202_flt_zonas/docs/evidence/README.md) | Evidencias |

---

## 6. Qué se implementó (checklist técnico)

### Plataforma / gobernanza
- [x] Catálogos Unity Catalog `g202_flt_carbono` / `g202_flt_zonas`
- [x] Contratos YAML + outputs `fact_*` + `mv_*` + `vw_*`
- [x] Tags / comentarios en Gold (VW publish)
- [x] Tablas de control `ctl_pipeline_runs`, `ctl_quality_results`
- [x] Volume `bronze.landing` + sample_data

### Pipeline carbono
- [x] Bronze: consumo, descargas, embarcaciones (MERGE + hash)
- [x] Silver: normalización + flags
- [x] Gold: FUI `fact_intensidad_carbono`
- [x] Quality en Bronze / Silver / Gold
- [x] Publish: MV (Warehouse) + VW + evidence
- [x] Job UI `g202_flt_carbono_mensual` → **Satisfactorio**
- [ ] Pegar URL Job + capturas en `docs/evidence/`
- [ ] Commit/push GitHub actualizado

### Pipeline zonas
- [x] Notebooks medallion + gold_publish + contrato
- [x] Spec Job UI documentada
- [ ] Job Databricks `Succeeded`
- [ ] MV + VW visibles en Catalog
- [ ] Evidencias + URL

### Orquestación
- [x] DAGs Airflow en `dsai-de-airflow/dags/` (ingesta → ADLS Raw validada)
- [x] Puente ADLS → Volume → Bronze (`01_sync_landing_from_adls` + tarea Job `sync_landing`)
- [ ] Trigger Databricks desde Airflow (opcional / rúbrica §24)

### Entrega académica
- [ ] Presentación ejecutiva
- [ ] Presentación técnica
- [ ] Prueba de bloqueo de calidad (mes inválido) + captura

---

## 7. Fuentes de datos (resumen)

### Carbono
| Landing | Tabla Bronze |
|---|---|
| `landing/consumo/` | `bronze.raw_consumo_ep` |
| `landing/descargas/` | `bronze.raw_descargas` |
| `landing/embarcaciones/` | `bronze.raw_embarcaciones` |

### Zonas
| Landing | Tabla Bronze |
|---|---|
| `landing/vms/` | `bronze.raw_vms_tasa` (o nombre del notebook) |
| `landing/esfuerzo_gfw/` | esfuerzo GFW |
| `landing/puertos/` | puertos |

Detalle: `docs/source_mapping.md` de cada producto.

---

## 8. Decisiones técnicas relevantes

1. **Publish dentro de Gold** (`src/gold_publish/`), no carpeta `publish/` aparte.
2. **Numeración:** `30` fact → `35` quality_gold → `32` MV → `33` VW → `34` evidence.
3. **MV solo con SQL Warehouse;** VW y resto en DSAI Cluster.
4. **Parámetros del Job:** preferir valores fijos en la UI (evitar error de `job.parameters` no definidos); los widgets del notebook tienen defaults.
5. **Idempotencia Bronze:** MERGE por hash de fila.
6. **Calidad crítica** bloquea avance a publicación.

---

## 9. Próximos pasos sugeridos

1. Correr `01_sync_landing_from_adls` con `storage_account` + `run_date` y verificar Volume.
2. Re-ejecutar Jobs con tarea `sync_landing` (o agregar la tarea en la UI si el Job ya existía).
3. Completar evidencias (Job, Catalog, ADLS, Airflow) + URL en README.
4. GitHub Data Products + presentaciones.
5. (Opcional) Trigger Databricks desde Airflow.

---

*Documento vivo: actualizar la sección 2 y el checklist 6 cuando avance zonas / evidencias.*
