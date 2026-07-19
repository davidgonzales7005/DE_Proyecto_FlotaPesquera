# Arquitectura — g202 `flt_zonas`

```text
VMS / GFW / Puertos
        │
        ▼
Airflow g202_flt_zonas_ingesta → ADLS G202
        │
        ▼
Databricks Job g202_flt_zonas_semanal
  bronze: raw_vms_tasa, raw_esfuerzo_gfw, raw_puertos
  silver: slv_posiciones, slv_faenas, slv_zona_esfuerzo, slv_zona_tonelaje
  gold:   fact_zonas_potencial_pesca
  gold_publish: mv_* (32) + vw_* (33) + evidence (34)
  quality_gold: 35 (antes de publicar)
        │
        ├── consume ONLY → g202_flt_carbono.gold.vw_intensidad_carbono
        └── NO consume silver/bronze de carbono
```

## Definiciones V1

| Concepto | Definición |
|---|---|
| Faena | Segmento continuo entre visitas a puerto o gaps > 6 h |
| Radio puerto | 5 km |
| Zona | Grilla 0.5° lat/lon |
| Toneladas | Proxy V1: horas VMS en zona (calibrar con descargas reales) |
| Score | Regla lineal explicable, no ML |
