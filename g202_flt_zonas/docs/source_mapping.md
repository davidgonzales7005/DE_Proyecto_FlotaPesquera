# Source mapping — flt_zonas

| Fuente | Archivo muestra | Clave |
|---|---|---|
| VMS | `vms_2021_w2.csv` | vessel_id + timestamp |
| GFW | `esfuerzo_gfw_2021.csv` | cell + date |
| Puertos | `puertos.csv` | puerto_id |
| Carbono Gold | `vw_intensidad_carbono` | anio (promedio FUI) |

## Decisiones

- Match espacial: grilla 0.5°
- No fuzzy matching de nombres de embarcación en V1 VMS (usa vessel_id)
- Consumo Mesh solo vía Gold de `flt_carbono`
