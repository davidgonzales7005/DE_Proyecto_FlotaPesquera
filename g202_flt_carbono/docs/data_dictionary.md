# Diccionario de datos — `g202_flt_carbono`

## Gold — `fact_intensidad_carbono` / `vw_intensidad_carbono`

| Columna | Tipo | Descripción |
|---|---|---|
| embarcacion_id | STRING | Hash SHA-256 de matrícula + nombre normalizado |
| embarcacion_norm | STRING | Nombre de embarcación normalizado |
| ind_propiedad | STRING | `propia` / `tercera` |
| anio | INT | Año del grano |
| mes | INT | Mes del grano (1–12) |
| diesel_kg | DOUBLE | Diésel en kg (solo filas consumo ok) |
| diesel_litros | DOUBLE | Diésel en litros |
| desembarque_t | DOUBLE | Desembarque en toneladas |
| fui_kg_t | DOUBLE | kg diésel / t desembarcada (menor es mejor) |
| rendimiento_kg_l | DOUBLE | kg desembarcados / litro diésel (mayor es mejor) |
| cobertura_pct | DOUBLE | 100 si hay consumo y descarga; 50 si solo uno; 0 si ninguno |
| flag_datos | STRING | `ok` u observación de calidad |
| factor_emision_ver | STRING | `pendiente_validacion` en V1 (no publicar CO₂e) |
| product_version | STRING | Versión del producto |
| processed_at | TIMESTAMP | Momento de materialización Gold |

## Grano

`embarcacion_id + anio + mes`
