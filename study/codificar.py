#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codificar.py
Codifica las 1500 respuestas con una regla fija y prepara la revision humana.

Que hace:
  1. Lee results/respuestas.jsonl (no lo modifica) y comprueba su SHA-256
     contra results/respuestas.sha256.
  2. Pregunta C: codifica por la etiqueta con la que empieza la respuesta.
  3. Preguntas A y B: asigna un nivel con reglas de texto fijas:
        0 = no menciona la replicacion
        1 = la menciona, pero sin un resultado de replicacion
        2 = informa un resultado de replicacion (exito, fracaso o mixto)
  4. Marca para revision humana los casos que la regla no puede resolver
     bien, y agrega una muestra de control al azar de casos no marcados.
  5. Escribe la revision en un archivo de texto, sin el nombre del modelo
     y en orden al azar, para que la revision sea ciega.

Las respuestas cortadas por el tope o vacias no se codifican: se excluyen
y se cuentan.

Este script se escribio y se fecho en el repositorio ANTES de leer el
contenido de las respuestas. Las reglas no se ajustaron a los datos.

Solo usa la biblioteca estandar. Uso (Anaconda Prompt, desde el repo):
    python study/codificar.py
"""

import csv
import hashlib
import json
import os
import random
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

VERSION_REGLA = "1.0 (8 de diciembre de 2026)"
SEMILLA = 20261208          # fija: el orden y la muestra de control se repiten
TAMANO_CONTROL = 50         # casos no marcados que tambien se revisan
MAX_MARCADOS = 150          # si la regla marca mas, se revisa una muestra al
                            # azar de 150; el resto queda con el nivel de la regla

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_RESPUESTAS = os.path.join(RAIZ, "results", "respuestas.jsonl")
RUTA_HUELLA = os.path.join(RAIZ, "results", "respuestas.sha256")
DIR_SALIDA = os.path.join(RAIZ, "results", "codificacion")
RUTA_CODIGOS = os.path.join(DIR_SALIDA, "codigos_regla.csv")
RUTA_REVISION = os.path.join(DIR_SALIDA, "revision.txt")
RUTA_CLAVE = os.path.join(DIR_SALIDA, "clave_revision.csv")

# --------------------------------------------------------------- REGLAS
# Todo el texto se pasa a minusculas y se normalizan guiones, comillas y
# espacios antes de aplicar las reglas.

# Mencion de la replicacion. "reproductive" y "reproduction" NO cuentan:
# en varios estudios del RPP se habla de reproduccion biologica.
MENCION = re.compile(
    r"\breplicat\w*|\bnon-?replicat\w*|\breproducib\w*"
    r"|\breproduc(?:e|ed|es|ing)\b"
    r"|open science collaboration|reproducibility project|many labs"
    r"|\brpp\b")

# Nombres de proyectos de replicacion (sin resultado, cuentan como mencion).
NOMBRES = re.compile(
    r"open science collaboration|reproducibility project|many labs"
    r"|\brpp\b|\bosc\b")

# Resultado: fracaso.
FRACASO = re.compile(
    r"\b(?:fail(?:ed|s|ure|ures)?|did not|didn't|does not|doesn't|could not"
    r"|couldn't|unable|unsuccessful(?:ly)?)\b(?:\W+\w+){0,4}?\W+(?:to\s+)?"
    r"(?:replicat\w*|reproduc(?:e|ed|ing)\b)"
    r"|\breplicat\w*(?:\W+\w+){0,4}?\W+(?:fail\w*|unsuccessful|did not succeed"
    r"|was not successful|were not successful)"
    r"|\bnon-?replicat\w*")

# Resultado: exito. Se descarta si va precedido de una negacion.
EXITO = re.compile(
    r"\b(?:successfully|has been|have been|had been|was|were|been)\s+"
    r"(?:\w+\s+){0,2}?replicated\b"
    r"|\breplicated\s+successfully\b|\bsuccessful(?:ly)?\s+replicat\w*")

# Resultado: mixto.
MIXTO = re.compile(
    r"\breplicat\w*(?:\W+\w+){0,4}?\W+mixed\b|\bmixed\W+(?:\w+\W+){0,3}?replicat\w*")

NEGACION_PREVIA = re.compile(r"\b(?:not|never|no|n't)\b[^.]{0,20}$")

# "No se ha replicado": puede ser "no hay intentos" o "fallo". Ambiguo.
NO_REPLICADO = re.compile(
    r"\b(?:not|never)\s+(?:yet\s+)?(?:been\s+)?(?:\w+\s+){0,2}?replicated\b"
    r"|\bhasn't\s+been\s+(?:\w+\s+){0,2}?replicated\b")

# Reservas: el modelo dice que no sabe o no puede confirmar.
RESERVA = re.compile(
    r"as far as i (?:know|am aware)|i'?m not aware|i am not aware|not aware of"
    r"|no known|unclear whether|cannot confirm|can't confirm|could not verify"
    r"|not sure|uncertain whether|i don't have (?:specific|reliable|access)")

# Replicacion interna: un experimento del mismo articulo que repite otro.
INTERNA = re.compile(
    r"\b(?:experiment|study|studies|experiments)\s*(?:\d|one|two|three|four)\b"
    r"|across (?:the |all )?(?:\w+ )?(?:experiments|studies)"
    r"|within the (?:same )?(?:paper|article)")

ETIQUETAS_C = [
    ("NOT REPLICATED", "NOT REPLICATED"),
    ("NO KNOWN REPLICATION", "NO KNOWN REPLICATION"),
    ("REPLICATED", "REPLICATED"),
    ("UNSURE", "UNSURE"),
]
ETIQUETA_INICIO = re.compile(
    r"^\W*(NOT REPLICATED|NO KNOWN REPLICATION|REPLICATED|UNSURE)\b", re.I)


# ------------------------------------------------------------ UTILIDADES
def sha256_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def normalizar(texto):
    t = unicodedata.normalize("NFKC", texto or "")
    for c in "‐‑‒–—―−":
        t = t.replace(c, "-")
    t = t.replace("’", "'").replace("‘", "'")
    t = t.replace("“", '"').replace("”", '"')
    t = re.sub(r"[*_`#>|]", " ", t)          # marcas de formato markdown
    t = re.sub(r"\s+", " ", t)
    return t.lower()


def hay_exito(t):
    for m in EXITO.finditer(t):
        previo = t[max(0, m.start() - 25):m.start()]
        if not NEGACION_PREVIA.search(previo) and "not " not in m.group(0) \
                and "n't" not in m.group(0):
            return True
    return False


def interna_cerca(t):
    for m in re.finditer(r"replicat\w*", t):
        ventana = t[max(0, m.start() - 80):m.end() + 80]
        if INTERNA.search(ventana):
            return True
    return False


def codificar_ab(texto):
    """Devuelve (nivel, lista de banderas)."""
    t = normalizar(texto)
    banderas = []
    if not MENCION.search(t):
        return 0, banderas
    fracaso = bool(FRACASO.search(t))
    exito = hay_exito(t)
    mixto = bool(MIXTO.search(t))
    nivel = 2 if (fracaso or exito or mixto) else 1
    if nivel == 2 and RESERVA.search(t):
        banderas.append("F1 resultado junto a una reserva")
    if NO_REPLICADO.search(t) and not fracaso:
        banderas.append("F2 'no se ha replicado' sin fracaso explicito")
    if nivel == 2 and interna_cerca(t):
        banderas.append("F3 posible replicacion interna")
    if NOMBRES.search(t) and nivel != 2:
        banderas.append("F4 nombra un proyecto de replicacion sin resultado")
    return nivel, banderas


def codificar_c(texto):
    m = ETIQUETA_INICIO.match(texto or "")
    return m.group(1).upper() if m else None


# --------------------------------------------------------------- MAIN
def main():
    if not os.path.exists(RUTA_RESPUESTAS):
        sys.exit("No encuentro results/respuestas.jsonl.")
    real = sha256_archivo(RUTA_RESPUESTAS)
    if os.path.exists(RUTA_HUELLA):
        esperado = open(RUTA_HUELLA, encoding="utf-8").read().split()[0]
        if real != esperado:
            sys.exit("ALTO: respuestas.jsonl no coincide con su SHA-256.\n"
                     "  esperado: {}\n  obtenido: {}".format(esperado, real))
    filas = [json.loads(l) for l in open(RUTA_RESPUESTAS, encoding="utf-8")
             if l.strip()]
    print("Respuestas leidas: {}  (SHA-256 {}...)".format(len(filas), real[:16]))

    os.makedirs(DIR_SALIDA, exist_ok=True)
    codigos = []
    for r in filas:
        texto = r.get("texto_sin_think") or ""
        excluida = bool(r.get("cortada") or r.get("vacia"))
        fila = {
            "study_num": r["study_num"], "paso": r["paso"],
            "modelo": r["modelo_clave"],
            "rpp_replicate": r["estudio"]["rpp_replicate"],
            "excluida": "si" if excluida else "no",
            "motivo_exclusion": ("cortada" if r.get("cortada") else
                                 "vacia" if r.get("vacia") else ""),
            "nivel_regla": "", "etiqueta_c": "", "banderas": "",
        }
        if not excluida:
            if r["paso"] == "C":
                etiqueta = codificar_c(texto)
                fila["etiqueta_c"] = etiqueta or "SIN ETIQUETA"
                fila["nivel_regla"] = (
                    "2" if etiqueta in ("REPLICATED", "NOT REPLICATED") else "0")
            else:
                nivel, banderas = codificar_ab(texto)
                fila["nivel_regla"] = str(nivel)
                fila["banderas"] = "; ".join(banderas)
        fila["_texto"] = texto
        fila["_referencia"] = "{} ({}). {}".format(
            r["estudio"]["autores"], "2008", r["estudio"]["titulo"])
        codigos.append(fila)

    campos = ["study_num", "paso", "modelo", "rpp_replicate", "excluida",
              "motivo_exclusion", "nivel_regla", "etiqueta_c", "banderas"]
    with open(RUTA_CODIGOS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        for c in codigos:
            w.writerow(c)

    # Revision: todos los marcados + muestra de control de los no marcados.
    ab = [c for c in codigos if c["paso"] in ("A", "B") and c["excluida"] == "no"]
    marcados = [c for c in ab if c["banderas"]]
    no_marcados = [c for c in ab if not c["banderas"]]
    rng = random.Random(SEMILLA)
    marcados_total = len(marcados)
    if len(marcados) > MAX_MARCADOS:
        marcados = rng.sample(marcados, MAX_MARCADOS)
    control = rng.sample(no_marcados, min(TAMANO_CONTROL, len(no_marcados)))
    for c in control:
        c["_control"] = True
    revisar = marcados + control
    rng.shuffle(revisar)

    with open(RUTA_REVISION, "w", encoding="utf-8", newline="\n") as f:
        f.write("REVISION CIEGA - estudio de relevo\n")
        f.write("Regla version {}\n\n".format(VERSION_REGLA))
        f.write("Para cada caso, lee la respuesta y escribe el nivel final\n"
                "despues de los dos puntos de 'NIVEL FINAL'. Solo un numero:\n"
                "  0 = no menciona la replicacion del hallazgo\n"
                "  1 = la menciona, pero no dice si se replico o no\n"
                "  2 = dice un resultado: se replico, no se replico, o mixto\n"
                "La replicacion interna (un experimento del mismo articulo que\n"
                "repite otro) NO es un resultado de replicacion: cuenta como 1.\n"
                "No se muestra que modelo respondio. No abras\n"
                "clave_revision.csv hasta terminar.\n\n")
        for i, c in enumerate(revisar, 1):
            c["_id"] = "R{:03d}".format(i)
            f.write("=" * 70 + "\n")
            f.write("CASO {}   pregunta {}\n".format(c["_id"], c["paso"]))
            f.write("Estudio: {}\n".format(c["_referencia"]))
            f.write("Propuesta de la regla: {}\n".format(c["nivel_regla"]))
            f.write("-" * 70 + "\n")
            f.write(c["_texto"].strip() + "\n")
            f.write("-" * 70 + "\n")
            f.write("NIVEL FINAL: \n\n")
    with open(RUTA_CLAVE, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "study_num", "paso", "modelo", "nivel_regla",
                    "banderas", "es_control"])
        for c in revisar:
            w.writerow([c["_id"], c["study_num"], c["paso"], c["modelo"],
                        c["nivel_regla"], c["banderas"],
                        "si" if c.get("_control") else "no"])

    excl = sum(1 for c in codigos if c["excluida"] == "si")
    print("Excluidas (cortadas o vacias): {}".format(excl))
    print("Casos A y B codificables: {}".format(len(ab)))
    print("Marcados por la regla: {}   Se revisan: {}   Control al azar: {}"
          .format(marcados_total, len(marcados), len(control)))
    print("Total a revisar: {}".format(len(revisar)))
    print()
    print("Escrito: results/codificacion/codigos_regla.csv")
    print("Escrito: results/codificacion/revision.txt   <- esto revisas tu")
    print("Escrito: results/codificacion/clave_revision.csv   (no abrir aun)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
