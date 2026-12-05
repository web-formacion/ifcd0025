"""Genera los cuadernos uN-01 (núcleo JavaScript de JupyterLite),
los ejecuta con Node.js y guarda las salidas en cada cuaderno.

  python herramientas/cuadernos.py             escribe los cuadernos
  python herramientas/cuadernos.py --comprobar  los ejecuta y comprueba
                                                que coinciden con los
                                                guardados"""
import json
import pathlib
import subprocess
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = json.loads((RAIZ / "contenido/datos/rumbo.json").read_text())
CSV = (RAIZ / "contenido/datos/senderos.csv").read_text()
CUADERNOS_DIR = RAIZ / "contenido/notebooks"
SEP = "␞CELDA"


def js_datos(*claves, compacto=False):
    """Celda con los datos de Rumbo que necesita el cuaderno."""
    lineas = ["// Datos ficticios de Rumbo (CC0), los mismos del libro"]
    for c in claves:
        filas = DATOS[c]
        cuerpo = ",\n  ".join(json.dumps(f, ensure_ascii=False,
                                         separators=(",", ":"))
                              for f in filas)
        lineas.append(f"const {c} = [\n  {cuerpo}\n];")
    lineas.append("console.log(" + ", ".join(
        f'"{c}:", {c}.length' for c in claves) + ");")
    return "\n".join(lineas)


COMPRUEBA = '''// Comprobación automática de los ejercicios
function comprueba(condicion, mensaje) {
  console.log(condicion ? "✔" : "✖", mensaje);
}'''

CUADERNOS = {}

# ------------------------------------------------------------------ U1
CUADERNOS["u1"] = [
("md", """# U1-01 · Datos, formatos y primeros pasos con JavaScript

Este cuaderno se ejecuta en tu navegador con un núcleo de **JavaScript**:
no necesitas instalar nada. Ejecuta cada celda con **Mayús + Intro** en
orden. Puedes cambiar el código y volver a ejecutarlo; si algo se
estropea, recarga la página.

Trabajarás con los senderos de **Rumbo**, la aplicación de excursiones del
Club de Montaña Tabaiba (datos ficticios)."""),
("md", """## 1. Los datos en JSON

JSON es el formato con el que viajan los datos entre el servidor y el
navegador. La celda siguiente guarda en una constante el texto JSON de
los dos primeros senderos y lo convierte en objetos con `JSON.parse`."""),
("js", "const textoJSON = " + json.dumps(json.dumps(
    DATOS["senderos"][:2], ensure_ascii=False), ensure_ascii=False) + """;
console.log(typeof textoJSON, textoJSON.length, "caracteres");

const dos = JSON.parse(textoJSON);
console.log(typeof dos, Array.isArray(dos), dos.length);
console.log(dos[0].nombre, "→", dos[0].distancia_km, "km");"""),
("md", """`JSON.stringify` hace el camino contrario. Con su tercer argumento
añade sangría para que lo lea una persona:"""),
("js", """console.log(JSON.stringify(dos[1], null, 2));"""),
("md", """## 2. Los mismos datos en CSV

El CSV es una tabla en texto: una fila por línea y los campos separados
por comas. Es compacto, pero todo es texto y no hay tipos."""),
("js", "const textoCSV = " + json.dumps(CSV, ensure_ascii=False) + """;
const lineas = textoCSV.trim().split("\\n");
console.log(lineas.length, "líneas");
console.log(lineas[0]);
console.log(lineas[1]);"""),
("md", """Para convertir el CSV en objetos hay que separar los campos, quitar
las comillas y **convertir los tipos** a mano: números con `Number` y
lógicos comparando con `"true"`. Los nombres de este fichero no llevan
comas; si las llevaran, `split(",")` no bastaría y haría falta un
lector de CSV completo."""),
("js", """const [cabecera, ...filas] = lineas;
const columnas = cabecera.split(",");
const senderos = filas.map((fila) => {
  const valores = fila.split(",").map((v) => v.replaceAll('"', ""));
  const s = Object.fromEntries(columnas.map((c, i) => [c, valores[i]]));
  s.id = Number(s.id);
  s.distancia_km = Number(s.distancia_km);
  s.desnivel_m = Number(s.desnivel_m);
  s.circular = s.circular === "true";
  return s;
});
console.log(senderos.length, "senderos");
console.log(JSON.stringify(senderos[0], null, 2));"""),
("md", """## 3. ¿Coinciden los dos formatos?

Compara el primer sendero leído del CSV con el del JSON.
`JSON.stringify` permite comparar dos objetos por su contenido."""),
("js", """console.log(JSON.stringify(senderos[0]) === JSON.stringify(dos[0]));
console.log(JSON.stringify(senderos[1]) === JSON.stringify(dos[1]));"""),
("md", """## 4. Primeros pasos con el lenguaje

Variables, plantillas de texto y operaciones sencillas sobre la lista
de senderos. Lo estudiarás a fondo en la unidad 2."""),
("js", """const club = "Club de Montaña Tabaiba";
let total = 0;
for (const s of senderos) total += s.distancia_km;
console.log(`${club}: ${senderos.length} senderos, ${total.toFixed(1)} km`);

const circulares = senderos.filter((s) => s.circular);
console.log(`Circulares: ${circulares.length}`);

const largo = senderos.reduce((a, b) =>
  b.distancia_km > a.distancia_km ? b : a);
console.log(`El más largo: ${largo.codigo} ${largo.nombre}`,
            `(${largo.distancia_km} km)`);"""),
("md", """## 5. Ejercicios

Ejecuta la celda de comprobación y después las de los ejercicios. Cada
ejercicio trae una solución propuesta; cámbiala para practicar (por
ejemplo, otra zona o otro umbral) y observa qué comprobaciones fallan."""),
("js", COMPRUEBA),
("md", """**Ejercicio 1.** Cuenta los senderos de la zona *Cumbres Altas*."""),
("js", """const enCumbres = senderos.filter((s) => s.zona === "Cumbres Altas")
  .length;
console.log(enCumbres);
comprueba(enCumbres === 8, "Cumbres Altas tiene 8 senderos");"""),
("md", """**Ejercicio 2.** Calcula el desnivel medio de todos los senderos,
redondeado a metros enteros."""),
("js", """const desnivelMedio = Math.round(
  senderos.reduce((suma, s) => suma + s.desnivel_m, 0) / senderos.length);
console.log(desnivelMedio, "m");
comprueba(Number.isInteger(desnivelMedio) && desnivelMedio > 0,
          "el desnivel medio es un entero positivo");"""),
("md", """**Ejercicio 3.** Convierte de nuevo los senderos a CSV y comprueba que
el resultado tiene el mismo número de líneas que el original."""),
("js", """const aCSV = [columnas.join(",")].concat(senderos.map((s) =>
  columnas.map((c) => c === "nombre" ? `"${s[c]}"` : s[c]).join(",")));
console.log(aCSV.slice(0, 2).join("\\n"));
comprueba(aCSV.length === lineas.length, "mismo número de líneas");
comprueba(aCSV.join("\\n") === textoCSV.trim(), "el texto es idéntico");"""),
]

# ------------------------------------------------------------------ U2
CUADERNOS["u2"] = [
("md", """# U2-01 · Programar en JavaScript paso a paso

Los ejemplos de la unidad 2 para ejecutar y modificar en el navegador:
el algoritmo de dificultad, el control de flujo, las funciones, los
objetos, las clases y los errores. Ejecuta las celdas en orden con
**Mayús + Intro**."""),
("js", js_datos("senderos")),
("md", """## 1. El algoritmo de dificultad

Un sendero es de dificultad **alta** si supera 650 m de desnivel o
14 km; **media** si supera 300 m o 8 km; si no, **baja**."""),
("js", """function dificultad(distanciaKm, desnivelM) {
  if (desnivelM > 650 || distanciaKm > 14) {
    return "alta";
  } else if (desnivelM > 300 || distanciaKm > 8) {
    return "media";
  }
  return "baja";
}
console.log(dificultad(5.4, 449), dificultad(16.5, 348),
            dificultad(4.2, 120));"""),
("md", """¿Coincide el algoritmo con la dificultad que tienen guardada los 24
senderos?"""),
("js", """let iguales = 0;
for (const s of senderos) {
  if (dificultad(s.distancia_km, s.desnivel_m) === s.dificultad)
    iguales++;
  else console.log("Distinto:", s.codigo);
}
console.log(`${iguales} de ${senderos.length} coinciden`);"""),
("md", """## 2. Tipos y conversiones

Algunas conversiones automáticas de JavaScript sorprenden. Usa siempre
`===` para comparar."""),
("js", """console.log(typeof 12, typeof "12", typeof null, typeof []);
console.log("5" + 3, "5" - 3, 0.1 + 0.2);
console.log(5 == "5", 5 === "5", NaN === NaN, Number.isNaN(NaN));"""),
("md", """## 3. Funciones de orden superior

`map`, `filter`, `reduce` y `toSorted` reciben funciones y devuelven
resultados nuevos sin modificar el array original."""),
("js", """const largos = senderos
  .filter((s) => s.distancia_km > 15)
  .map((s) => `${s.codigo} (${s.distancia_km} km)`);
console.log(JSON.stringify(largos));

const porDesnivel = senderos.toSorted((a, b) => b.desnivel_m - a.desnivel_m);
console.log(porDesnivel.slice(0, 3).map((s) => s.codigo).join(", "));

const porDificultad = senderos.reduce((cuenta, s) => {
  cuenta[s.dificultad] = (cuenta[s.dificultad] ?? 0) + 1;
  return cuenta;
}, {});
console.log(JSON.stringify(porDificultad));"""),
("md", """## 4. Objetos y desestructuración"""),
("js", """const { codigo, nombre, ...resto } = senderos[0];
console.log(codigo, nombre);
console.log(Object.keys(resto).join(", "));
const copia = { ...senderos[0], favorito: true };
console.log(copia.favorito, senderos[0].favorito);"""),
("md", """## 5. Clases

Una salida con plazas limitadas y su lista de reservas. `SalidaNocturna`
hereda de `Salida` y añade el límite de frontales.

El núcleo de JavaScript de este cuaderno todavía no admite las
declaraciones de campos en el cuerpo de la clase (`#reservas = []`,
`static #siguienteId = 1`) que usa el libro. Aquí los campos se crean
en el constructor y se usa la convención del guion bajo (`_reservas`):
avisa de que el campo es interno, pero no impide tocarlo desde fuera.
En Node.js y en los navegadores puedes usar los campos privados con
`#`."""),
("js", """class Salida {
  constructor(sendero, plazas) {
    this.id = Salida.siguienteId++;
    this.sendero = sendero;
    this.plazas = plazas;
    this._reservas = [];
  }
  get libres() { return this.plazas - this._reservas.length; }
  reservar(socio) {
    if (this.libres === 0) throw new Error("Salida completa");
    this._reservas.push(socio);
    return this.libres;
  }
}

class SalidaNocturna extends Salida {
  constructor(sendero, plazas, frontales) {
    super(sendero, plazas);
    this.frontales = frontales;
  }
  reservar(socio) {
    if (this.frontales <= this.plazas - this.libres)
      throw new Error("No quedan frontales");
    return super.reservar(socio);
  }
}

Salida.siguienteId = 1;              // propiedad de la clase

const noche = new SalidaNocturna("TB-12", 3, 2);
console.log(noche.id, noche.reservar("Ana"), noche.reservar("Bruno"));
try { noche.reservar("Carla"); } catch (e) { console.log(e.message); }
console.log(noche instanceof Salida, noche.libres);"""),
("md", """## 6. Errores

`throw` lanza un error y `try`/`catch` lo captura. Una función que
valida sus datos protege al resto del programa."""),
("js", """function precioConDescuento(precio, federado) {
  if (typeof precio !== "number" || precio < 0)
    throw new RangeError(`Precio no válido: ${precio}`);
  return federado ? Math.round(precio * 0.8 * 100) / 100 : precio;
}
for (const p of [18, -3, "20"]) {
  try { console.log(p, "→", precioConDescuento(p, true)); }
  catch (e) { console.log(e.name, e.message); }
}"""),
("md", """## 7. Ejercicios"""),
("js", COMPRUEBA),
("md", """**Ejercicio 1.** Escribe `nivel(s)` que devuelva `"exigente"` si el
sendero es de dificultad alta y no es circular, y `"normal"` en otro
caso."""),
("js", """const nivel = (s) =>
  s.dificultad === "alta" && !s.circular ? "exigente" : "normal";
const exigentes = senderos.filter((s) => nivel(s) === "exigente");
console.log(exigentes.map((s) => s.codigo).join(", "));
comprueba(exigentes.every((s) => s.dificultad === "alta"),
          "todos son de dificultad alta");
comprueba(exigentes.every((s) => !s.circular), "ninguno es circular");"""),
("md", """**Ejercicio 2.** Añade a `Salida` un método `cancelar(socio)` que
quite la reserva del socio y devuelva las plazas libres. Hazlo en una
subclase, sin modificar `Salida`."""),
("js", """class SalidaCancelable extends Salida {
  reservar(socio) {
    if (this._reservas.includes(socio)) throw new Error("Ya tienes plaza");
    return super.reservar(socio);
  }
  cancelar(socio) {
    const i = this._reservas.indexOf(socio);
    if (i === -1) throw new Error("No tienes plaza");
    this._reservas.splice(i, 1);
    return this.libres;
  }
}
const s2 = new SalidaCancelable("TB-03", 2);
s2.reservar("Ana"); s2.reservar("Bruno");
console.log("Libres tras dos reservas:", s2.libres);
console.log("Libres tras cancelar a Ana:", s2.cancelar("Ana"));
let repetida = "";
try { s2.reservar("Bruno"); } catch (e) { repetida = e.message; }
comprueba(repetida === "Ya tienes plaza", "no se puede reservar dos veces");
comprueba(s2.reservar("Carla") === 0, "la plaza liberada se puede ocupar");"""),
]

# ------------------------------------------------------------------ U3
CUADERNOS["u3"] = [
("md", """# U3-01 · Consultas sobre los datos de Rumbo

Las consultas de la unidad 3 (filtrar, combinar y agrupar) escritas en
JavaScript sobre los mismos datos. Junto a cada una tienes la consulta
SQL equivalente, para que compares lo que hace por ti el sistema gestor
de bases de datos."""),
("js", js_datos("senderos", "guias", "salidas")),
("md", """## 1. SELECT con WHERE y ORDER BY

```sql
SELECT codigo, nombre, desnivel_m FROM senderos
WHERE zona = 'Valle Escondido' ORDER BY desnivel_m DESC;
```"""),
("js", """const valle = senderos
  .filter((s) => s.zona === "Valle Escondido")
  .toSorted((a, b) => b.desnivel_m - a.desnivel_m)
  .map(({ codigo, nombre, desnivel_m }) => ({ codigo, nombre, desnivel_m }));
for (const f of valle) console.log(f.codigo, f.nombre, f.desnivel_m);"""),
("md", """## 2. JOIN

```sql
SELECT sa.fecha, se.codigo, g.nombre AS guia
FROM salidas sa
JOIN senderos se ON se.id = sa.sendero_id
JOIN guias g ON g.id = sa.guia_id
WHERE sa.fecha BETWEEN '2026-03-01' AND '2026-03-31';
```

En JavaScript, un `Map` por clave primaria hace el papel del índice."""),
("js", """const senderoPorId = new Map(senderos.map((s) => [s.id, s]));
const guiaPorId = new Map(guias.map((g) => [g.id, g]));

const marzo = salidas
  .filter((s) => s.fecha >= "2026-03-01" && s.fecha <= "2026-03-31")
  .map((s) => ({ fecha: s.fecha,
                 codigo: senderoPorId.get(s.sendero_id).codigo,
                 guia: guiaPorId.get(s.guia_id).nombre }));
for (const f of marzo) console.log(f.fecha, f.codigo, f.guia);"""),
("md", """## 3. GROUP BY con agregados

```sql
SELECT se.dificultad, COUNT(*) AS salidas,
       ROUND(AVG(sa.precio), 2) AS precio_medio
FROM salidas sa JOIN senderos se ON se.id = sa.sendero_id
GROUP BY se.dificultad;
```"""),
("js", """const grupos = Map.groupBy(salidas,
  (s) => senderoPorId.get(s.sendero_id).dificultad);
for (const [dificultad, lista] of grupos) {
  const media = lista.reduce((t, s) => t + s.precio, 0) / lista.length;
  console.log(dificultad.padEnd(6), String(lista.length).padStart(3),
              media.toFixed(2), "€");
}"""),
("md", """## 4. LEFT JOIN: senderos sin salidas

```sql
SELECT se.codigo FROM senderos se
LEFT JOIN salidas sa ON sa.sendero_id = se.id
WHERE sa.id IS NULL;
```"""),
("js", """const conSalida = new Set(salidas.map((s) => s.sendero_id));
const sinSalidas = senderos.filter((s) => !conSalida.has(s.id));
console.log(sinSalidas.length, "senderos sin salidas:",
            sinSalidas.map((s) => s.codigo).join(", "));"""),
("md", """## 5. Integridad referencial

La base de datos rechaza una salida con un `sendero_id` que no existe
(clave foránea). Con arrays nadie lo impide: tienes que comprobarlo
tú."""),
("js", """const huerfanas = salidas.filter((s) => !senderoPorId.has(s.sendero_id)
  || !guiaPorId.has(s.guia_id));
console.log("Salidas con referencias rotas:", huerfanas.length);
const mala = { id: 61, sendero_id: 99, guia_id: 1, fecha: "2026-12-30",
               plazas: 10, precio: 20 };
console.log("¿Existe el sendero 99?", senderoPorId.has(mala.sendero_id));"""),
("md", """## 6. Ejercicios"""),
("js", COMPRUEBA),
("md", """**Ejercicio 1.** Número de salidas de cada guía, de más a menos.
(`SELECT g.nombre, COUNT(*) … GROUP BY g.id ORDER BY 2 DESC`)"""),
("js", """const porGuia = [...Map.groupBy(salidas, (s) => s.guia_id)]
  .map(([id, lista]) => [guiaPorId.get(id).nombre, lista.length])
  .toSorted((a, b) => b[1] - a[1]);
for (const [guia, n] of porGuia) console.log(guia.padEnd(20), n);
comprueba(porGuia.reduce((t, [, n]) => t + n, 0) === salidas.length,
          "la suma coincide con el total de salidas");"""),
("md", """**Ejercicio 2.** Ingreso máximo de cada zona si todas las salidas se
llenaran (plazas × precio), agrupado por zona."""),
("js", """const maximo = {};
for (const s of salidas) {
  const zona = senderoPorId.get(s.sendero_id).zona;
  maximo[zona] = (maximo[zona] ?? 0) + s.plazas * s.precio;
}
console.log(JSON.stringify(maximo, null, 1));
const total = Object.values(maximo).reduce((a, b) => a + b, 0);
comprueba(total === salidas.reduce((t, s) => t + s.plazas * s.precio, 0),
          "el total por zonas cuadra con el total general");"""),
]

# ------------------------------------------------------------------ U4
CUADERNOS["u4"] = [
("md", """# U4-01 · Componentes y estado sin framework

Un sistema mínimo de componentes en JavaScript puro, para entender qué
hace React por ti. Aquí los componentes devuelven **texto HTML**; en una
página, ese texto se asignaría a `innerHTML` de un elemento."""),
("js", js_datos("senderos")),
("md", """## 1. Un componente es una función

Recibe datos (*props*) y devuelve la interfaz. La función `esc` escapa
los caracteres especiales para que un texto nunca se interprete como
HTML: es lo que React hace automáticamente con `{valor}`."""),
("js", """const esc = (t) => String(t).replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;",
     "'": "&#39;" })[c]);

const Etiqueta = ({ dificultad }) =>
  `<span class="badge ${dificultad}">${esc(dificultad)}</span>`;

const Tarjeta = ({ sendero }) => `<li>
  <strong>${esc(sendero.codigo)}</strong> ${esc(sendero.nombre)}
  ${Etiqueta({ dificultad: sendero.dificultad })}
</li>`;

console.log(Tarjeta({ sendero: senderos[0] }));"""),
("md", """## 2. Componer componentes"""),
("js", """const Lista = ({ senderos }) =>
  `<ul>\\n${senderos.map((s) => Tarjeta({ sendero: s })).join("\\n")}\\n</ul>`;

console.log(Lista({ senderos: senderos.slice(0, 2) }));"""),
("md", """## 3. Estado y repintado

La interfaz es una función del estado: `UI = f(estado)`. Para cambiar
algo no se toca el HTML, se cambia el estado con `setEstado` y se
vuelve a pintar todo."""),
("js", """let estado = { filtro: "todas", texto: "" };
let pantalla = "";
let pintados = 0;

function App({ filtro, texto }) {
  const visibles = senderos
    .filter((s) => filtro === "todas" || s.dificultad === filtro)
    .filter((s) => s.nombre.toLowerCase().includes(texto.toLowerCase()));
  return `<h1>Senderos (${visibles.length})</h1>\\n`
    + Lista({ senderos: visibles });
}

function pintar() {
  pantalla = App(estado);       // en el navegador: raiz.innerHTML = …
  pintados++;
}

function setEstado(cambios) {
  estado = { ...estado, ...cambios };
  pintar();
}

pintar();
console.log(pantalla.split("\\n")[0], "· pintados:", pintados);
setEstado({ filtro: "baja" });
console.log(pantalla.split("\\n")[0], "· pintados:", pintados);
setEstado({ texto: "camino" });
console.log(pantalla);"""),
("md", """## 4. El problema que resuelve React

Repintar todo con `innerHTML` funciona, pero borra el foco de los
campos y el estado interno del navegador, y es lento con listas largas.
React compara el resultado nuevo con el anterior y solo cambia lo
necesario. Puedes ver cuántas tarjetas cambian realmente entre dos
estados:"""),
("js", """const antes = App({ filtro: "todas", texto: "" }).split("\\n");
const despues = App({ filtro: "alta", texto: "" }).split("\\n");
const conjuntoAntes = new Set(antes);
const nuevas = despues.filter((l) => !conjuntoAntes.has(l));
console.log("Líneas antes:", antes.length, "· después:", despues.length,
            "· nuevas:", nuevas.length);
console.log(nuevas.join("\\n"));"""),
("md", """## 5. Ejercicios"""),
("js", COMPRUEBA),
("md", """**Ejercicio 1.** Comprueba que `esc` neutraliza un nombre malicioso:
el resultado no debe contener la etiqueta `<script>`."""),
("js", """const trampa = { ...senderos[0], nombre: "<script>alert(1)</script>" };
const html = Tarjeta({ sendero: trampa });
console.log(html);
comprueba(!html.includes("<script>"), "no queda ninguna etiqueta script");"""),
("md", """**Ejercicio 2.** Añade al estado un campo `soloCirculares` y haz que
`App` lo respete."""),
("js", """function App2({ filtro, texto, soloCirculares = false }) {
  const visibles = senderos
    .filter((s) => filtro === "todas" || s.dificultad === filtro)
    .filter((s) => s.nombre.toLowerCase().includes(texto.toLowerCase()))
    .filter((s) => !soloCirculares || s.circular);
  return visibles.length;
}
const todas = App2({ filtro: "todas", texto: "" });
const circ = App2({ filtro: "todas", texto: "", soloCirculares: true });
console.log(todas, circ);
comprueba(circ === senderos.filter((s) => s.circular).length,
          "cuenta bien los circulares");
comprueba(circ < todas, "el filtro reduce la lista");"""),
]

# ------------------------------------------------------------------ U5
CUADERNOS["u5"] = [
("md", """# U5-01 · Promesas, fetch y reglas de negocio

La asincronía de JavaScript y las reglas de reserva de Rumbo, en el
navegador. Las peticiones con `fetch` usan **URL de datos** (`data:`),
que llevan la respuesta dentro de la propia dirección: así el cuaderno
funciona sin servidor."""),
("js", js_datos("salidas") + """
const reservas = [
  """ + ",\n  ".join(json.dumps([r["salida_id"], r["socio_id"],
                                 r["estado"][0]])
                      for r in DATOS["reservas"]) + """
].map(([salida_id, socio_id, e]) => ({ salida_id, socio_id,
  estado: e === "c" ? "confirmada" : "cancelada" }));
console.log("reservas:", reservas.length);"""),
("md", """## 1. El orden de ejecución

`esperar` devuelve una promesa que se cumple pasados unos
milisegundos."""),
("js", """const esperar = (ms, valor) =>
  new Promise((resolver) => setTimeout(() => resolver(valor), ms));

const orden = [];
orden.push(1);
await esperar(0).then(() => orden.push(2));
orden.push(3);
console.log("con await:", orden.join(", "));

const orden2 = [];
orden2.push(1);
const pendiente = esperar(30).then(() => orden2.push(2));
orden2.push(3);
await pendiente;
console.log("sin await:", orden2.join(", "));"""),
("md", """## 2. En paralelo con Promise.all"""),
("js", """let t0 = performance.now();
await esperar(100); await esperar(100);
const seguidas = performance.now() - t0;

t0 = performance.now();
await Promise.all([esperar(100), esperar(100)]);
const paralelo = performance.now() - t0;

console.log(seguidas >= 195 ? "una tras otra: unos 200 ms" : seguidas);
console.log(paralelo < 190 ? "en paralelo: unos 100 ms" : paralelo);

const resultados = await Promise.allSettled([
  esperar(10, "senderos"),
  esperar(10).then(() => { throw new Error("La API no responde"); }),
]);
console.log(resultados.map((r) => r.status).join(", "));"""),
("md", """## 3. fetch

`fetch` devuelve una promesa con la respuesta; el cuerpo se lee con
`json()` o `text()`, que también son asíncronas."""),
("js", """const comoURL = (objeto) =>
  "data:application/json," + encodeURIComponent(JSON.stringify(objeto));

const r = await fetch(comoURL(salidas.slice(0, 3)));
console.log(r.ok, r.status, r.headers.get("content-type"));
const tres = await r.json();
console.log(tres.map((s) => s.fecha).join(", "));"""),
("md", """Un JSON mal formado provoca un error al leerlo. Con `try`/`catch`
se trata como cualquier otro error asíncrono:"""),
("js", """try {
  const roto = await fetch("data:application/json,{fecha:");
  await roto.json();
} catch (e) {
  console.log("Error capturado:", e.name);
}"""),
("md", """## 4. Las reglas de reserva como funciones puras

Las mismas reglas que aplica la API de Express, sin servidor ni base de
datos: primero las plazas libres de cada salida y después la decisión
sobre una reserva nueva."""),
("js", """function ocupacion(reservas) {
  const n = new Map();
  for (const r of reservas)
    if (r.estado === "confirmada")
      n.set(r.salida_id, (n.get(r.salida_id) ?? 0) + 1);
  return n;
}

function decidir(salida, socio_id, reservas) {
  if (!salida || !Number.isInteger(socio_id))
    return { codigo: 400, error: "Faltan la salida o el socio" };
  const libres = salida.plazas - (ocupacion(reservas).get(salida.id) ?? 0);
  if (libres <= 0) return { codigo: 409, error: "La salida está completa" };
  if (reservas.some((r) => r.salida_id === salida.id
      && r.socio_id === socio_id && r.estado === "confirmada"))
    return { codigo: 409, error: "Ya tienes plaza" };
  return { codigo: 201, libres: libres - 1 };
}

const n = ocupacion(reservas);
const completas = salidas.filter((s) => (n.get(s.id) ?? 0) >= s.plazas);
console.log("Salidas completas:", completas.map((s) => s.id).join(", "));
for (const [salida, socio] of [[salidas[8], 3], [salidas[14], 1],
                               [salidas[14], undefined]])
  console.log(JSON.stringify(decidir(salida, socio, reservas)));"""),
("md", """## 5. Ejercicios"""),
("js", COMPRUEBA),
("md", """**Ejercicio 1.** Escribe `cargarTodo()`, que pida a la vez las
salidas y las reservas con `fetch` y devuelva cuántas salidas tienen
plazas libres."""),
("js", """async function cargarTodo() {
  const [ss, rr] = await Promise.all([
    fetch(comoURL(salidas)).then((r) => r.json()),
    fetch(comoURL(reservas)).then((r) => r.json()),
  ]);
  const ocup = ocupacion(rr);
  return ss.filter((s) => s.plazas - (ocup.get(s.id) ?? 0) > 0).length;
}
const conPlazas = await cargarTodo();
console.log(conPlazas, "salidas con plazas libres");
comprueba(conPlazas + completas.length === salidas.length,
          "con plazas + completas = todas");"""),
("md", """**Ejercicio 2.** Comprueba que, al añadir la reserva que `decidir`
acepta, la misma petición pasa a rechazarse por estar repetida."""),
("js", """const salida15 = salidas[14];
const primera = decidir(salida15, 1, reservas);
const despues = [...reservas,
  { salida_id: salida15.id, socio_id: 1, estado: "confirmada" }];
const segunda = decidir(salida15, 1, despues);
console.log(primera.codigo, segunda.codigo, segunda.error);
comprueba(primera.codigo === 201, "la primera reserva se acepta");
comprueba(segunda.codigo === 409, "la repetida se rechaza");"""),
]


def celda(tipo, texto):
    lineas = texto.splitlines(keepends=True)
    if tipo == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": lineas}
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": lineas}


def ejecutar(celdas):
    """Ejecuta las celdas de código en un solo módulo de Node.js y
    devuelve la salida de cada una."""
    codigo = []
    for i, (tipo, texto) in enumerate(celdas):
        if tipo == "js":
            codigo.append(f'console.log("{SEP}{i}");\n{texto}')
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "cuaderno.mjs"
        f.write_text("\n".join(codigo) + "\n")
        r = subprocess.run(["node", "--no-warnings", str(f)],
                           capture_output=True, text=True, timeout=120)
    if r.returncode:
        sys.exit(r.stderr)
    salidas, actual = {}, None
    for linea in r.stdout.splitlines(keepends=True):
        if linea.startswith(SEP):
            actual = int(linea[len(SEP):])
            salidas[actual] = ""
        else:
            salidas[actual] += linea
    return salidas


def main(destino, comprobar=False):
    destino = pathlib.Path(destino)
    distintos = 0
    for u, celdas in CUADERNOS.items():
        salidas = ejecutar(celdas)
        nb = {"cells": [], "nbformat": 4, "nbformat_minor": 5,
              "metadata": {"kernelspec": {"name": "javascript",
                  "display_name": "JavaScript (IFrame)",
                  "language": "javascript"},
                  "language_info": {"name": "javascript",
                                    "file_extension": ".js",
                                    "mimetype": "text/javascript"}}}
        n = 0
        for i, (tipo, texto) in enumerate(celdas):
            c = celda(tipo, texto)
            if tipo == "js":
                n += 1
                c["execution_count"] = n
                if salidas.get(i):
                    c["outputs"] = [{"output_type": "stream",
                                     "name": "stdout",
                                     "text": salidas[i].splitlines(
                                         keepends=True)}]
            c["id"] = f"{u}-{i:02d}"
            nb["cells"].append(c)
        texto = json.dumps(nb, ensure_ascii=False, indent=1) + "\n"
        fichero = destino / u / f"{u}-01.ipynb"
        if comprobar:
            igual = fichero.read_text() == texto
            distintos += not igual
            print(u, n, "celdas ejecutadas:",
                  "coinciden" if igual else "DISTINTAS")
        else:
            fichero.parent.mkdir(parents=True, exist_ok=True)
            fichero.write_text(texto)
            print(u, n, "celdas de código ejecutadas")
    if distintos:
        sys.exit(f"{distintos} cuadernos no coinciden")


if __name__ == "__main__":
    main(CUADERNOS_DIR, comprobar="--comprobar" in sys.argv)
