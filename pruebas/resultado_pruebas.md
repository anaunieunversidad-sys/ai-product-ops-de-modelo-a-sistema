# Resultado de pruebas - APP1 AI Product Ops

## Entorno de prueba

- Fecha de ejecución: 2026-05-04
- Proyecto: AI Product Ops: De Modelo a Sistema
- Framework previsto: Streamlit >= 1.40
- Pruebas ejecutadas: sintaxis Python + unitarias de economía y reporting

## Comandos ejecutados

```bash
python -m py_compile app.py pages/*.py utils/*.py
PYTHONPATH=. pytest -q
```

## Resultado global

Estado: APROBADO

Salida de pytest:

```text
....                                                                     [100%]
4 passed in 2.43s
```

## Casos de prueba realizados

| ID | Prueba | Objetivo | Resultado |
|---|---|---|---|
| T01 | Compilación Python | Verificar que app.py, páginas y utils no tienen errores de sintaxis | OK |
| T02 | compute_costs ejemplo Pro | Validar tokens, coste TI, coste operativo y coste total | OK |
| T03 | validación de FCR | Comprobar que se rechaza un FCR fuera de 0..1 | OK |
| T04 | generación SDD Markdown | Verificar que el reporte contiene secciones clave | OK |
| T05 | generación SDD PDF | Verificar que el PDF se genera y no está vacío | OK |

## Datos validados en T02

Escenario:

- Tickets: 1.000
- Tokens/ticket: 800
- Coste modelo: 0,80 €/1k tokens
- FCR: 0,72
- Coste hora agente: 25 €/h
- AHT por rebote: 15 min

Resultados esperados y obtenidos:

- Tokens totales: 800.000
- Coste TI: 640,00 €
- Coste por ticket humano rebotado: 6,25 €
- Coste operativo: 1.750,00 €
- Coste total: 2.390,00 €

## Conclusión

La APP1 queda preparada para entrega. La aplicación compila correctamente, los cálculos principales de unit economics funcionan, las validaciones básicas se ejecutan y el sistema genera el entregable SDD en Markdown/PDF.
