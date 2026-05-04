# AI Product Ops: De Modelo a Sistema

App didáctica en Streamlit para trabajar la transición de un modelo de IA aislado a un Sistema de Información operable, medible y gobernable.

## Qué incluye

- Framework People / Process / Data / Tech / Policy.
- Simulador TI vs SI: coste API frente a retrabajo humano.
- Wizard de diseño: pipeline, roles, métricas y guardrails.
- Auditoría y reporte: exportación de SDD en Markdown y PDF.

## Ejecutar en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Desplegar en Streamlit Community Cloud

1. Crear repositorio en GitHub.
2. Subir todos los archivos de esta carpeta.
3. En Streamlit Community Cloud, crear nueva app.
4. Seleccionar el repositorio, rama `main` y entrypoint `app.py`.
5. Desplegar.

## Estructura

```text
app.py
requirements.txt
README.md
.streamlit/config.toml
pages/
  1_home_framework.py
  2_simulador_ti_vs_si.py
  3_disenador_producto.py
  4_auditoria_reporte.py
utils/
  economics.py
  reporting.py
tests/
  test_economics.py
  test_reporting.py
```

## Resultado esperado de pruebas

Las pruebas verifican:

- cálculo correcto de coste TI, coste operativo y coste total;
- validación de entradas erróneas;
- generación del SDD en Markdown;
- generación de PDF no vacío.
