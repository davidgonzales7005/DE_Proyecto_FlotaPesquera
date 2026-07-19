# Source mapping — g202 `flt_carbono`

## Equipo

| Rol | Email |
|---|---|
| Leader / admin | david.gonzales@utec.edu.pe |
| Writer | gian.quiroz@utec.edu.pe |
| Writer | pedro.casaverde@utec.edu.pe |
| Writer | sherly.salazar@utec.edu.pe |

## Catálogo

`g202_flt_carbono` → schemas `bronze`, `silver`, `gold`

## Inventario V1 (muestra académica)

| Fuente | Archivo muestra | Formato | Unidad | Clave |
|---|---|---|---|---|
| Consumo | `consumo_ep_2021.csv` | CSV | galones US / mes | embarcación-mes |
| Descargas | `descargas_2021.csv` | CSV | kg | embarcación-fecha |
| Embarcaciones | `embarcaciones_maestro.csv` | CSV | maestro | matrícula + nombre |

## Decisiones de unidades

| Pregunta | Decisión V1 |
|---|---|
| ¿Galones estadounidenses? | Sí |
| ¿Consumo mensual? | Sí (no acumulado) |
| ¿Descarga en kg o t? | kg → se convierte a toneladas (`/1000`) |
| ¿Negativos? | Se conservan con `flag_datos=sospechoso` |
| ¿Fecha? | Fecha de descarga |
| ¿Matrícula en todas las fuentes? | Solo en maestro; match Silver por nombre normalizado |
| ¿Propiedad? | Campo `propiedad` del maestro |

## Alcance V1

- Especie: anchoveta
- Flota: propia
- Periodo: 2021

## Totales de control (muestra)

| Control | Valor |
|---|---:|
| total_galones_control_2021 | 58500 |
| total_descarga_control_2021 (kg) | 2240000 (sin TOTAL GENERAL = 2240000) |
| numero_embarcaciones_control | 3 propias usadas |
| numero_meses_control | 2 |

Actualizar estos valores cuando se carguen archivos reales de la pesquera.
