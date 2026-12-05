# IFCD0025 · Fundamentos de programación con HTML, CSS y JavaScript

Recursos interactivos de la especialidad formativa **IFCD0025**
(220 horas, familia Informática y comunicaciones, área profesional
Desarrollo). Los códigos QR del libro llevan a estas páginas:

| Código | Tipo | Recurso |
|---|---|---|
| U1-01 | Ejecuta | Cuaderno de la unidad: datos, formatos y primeros pasos con JavaScript |
| U1-02 | Compruébalo | Test de la unidad: la web, el software y sus herramientas |
| U2-01 | Ejecuta | Cuaderno de la unidad: programar en JavaScript paso a paso |
| U2-02 | Compruébalo | Test de la unidad: programación con JavaScript |
| U3-01 | Ejecuta | Cuaderno de la unidad: consultas sobre los datos de Rumbo |
| U3-02 | Compruébalo | Test de la unidad: almacén de datos |
| U4-01 | Ejecuta | Cuaderno de la unidad: componentes y estado sin framework |
| U4-02 | Compruébalo | Test de la unidad: interfaces de usuario |
| U5-01 | Ejecuta | Cuaderno de la unidad: promesas, fetch y reglas de negocio |
| U5-02 | Compruébalo | Test de la unidad: integración front-end y back-end |

Web: <https://web-formacion.github.io/ifcd0025/>

No es un sitio oficial del SEPE ni de FUNDAE. La web no usa cookies ni
recoge, guarda o envía ningún dato: los cuadernos y los tests se
ejecutan por completo en tu navegador.

## Cómo funcionan los cuadernos

Los cuadernos se abren en **JupyterLite** con el núcleo de
**JavaScript** y se ejecutan en el navegador, sin instalar nada.
Repiten sobre los datos de Rumbo los ejemplos de cada unidad del libro
y terminan con ejercicios que se comprueban solos.

El núcleo de JavaScript de JupyterLite todavía no admite las
declaraciones de campos dentro de las clases (`#privado = …`,
`static x = …`); el cuaderno de la unidad 2 lo explica y usa la
alternativa equivalente.

## Estructura

- `contenido/notebooks/uN/`: el cuaderno de cada unidad.
- `contenido/datos/`: los datos de Rumbo en JSON y CSV.
- `contenido/tests/`: preguntas de los tests de autoevaluación.
- `recursos.csv`: código, tipo, título y destino de cada recurso.
- `herramientas/cuadernos.py`: genera los cuadernos y los ejecuta con
  Node.js 22; con `--comprobar` verifica que las salidas guardadas
  coinciden con las de una ejecución nueva.
- `herramientas/construir.py`: genera la web en `_site/`; con
  `--sin-lab --libro main.tex` regenera el bloque de recursos del libro.
- `.github/workflows/pages.yml`: ejecuta los cuadernos con Node.js y
  publica la web en GitHub Pages.

Para construir la web en tu ordenador: Python 3.14,
`pip install -r requirements.txt` y `python herramientas/construir.py`.

## Datos

`rumbo.json` y `senderos.csv`: datos ficticios del Club de Montaña
Tabaiba generados para el libro con semilla fija, publicados con
licencia CC0. Las personas, los senderos y el club son inventados.

