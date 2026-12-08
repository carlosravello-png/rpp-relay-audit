#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
revision_extra.py
Prepara la SEGUNDA TANDA de revision humana (agregada despues de los
resultados, 8 de diciembre de 2026).

Por que existe:
  En la primera tanda se revisaron los casos que la regla marco como
  dudosos y una muestra de control. Las respuestas a A y B que la regla
  codifico como nivel 2 SIN marcarlas no se revisaron y conservaron el
  nivel de la regla. En la muestra de control, la revision mantuvo ese
  nivel 2 solo en parte de esos casos. Esta tanda revisa todos los que
  faltan, con las mismas instrucciones y el mismo formato ciego.

Que hace:
  1. Comprueba el SHA-256 de results/respuestas.jsonl (no lo modifica).
  2. Toma las respuestas a A y B, no excluidas, con nivel de la regla 2,
     que NO estan en clave_revision.csv (primera tanda).
  3. Las escribe en orden al azar (semilla fija) y sin el nombre del modelo:
        results/codificacion/revision2.txt        <- la llena el autor
        results/codificacion/revision2_jess.txt   <- la llena la segunda
                                                     codificadora
        results/codificacion/clave_revision2.csv  (no abrir hasta terminar)
  4. No sobrescribe: si alguno de esos archivos ya existe, se detiene.

No cambia la regla ni las instrucciones. Los casos van de R201 en adelante
para no chocar con los R001-R118 de la primera tanda.

Solo usa la biblioteca estandar. Uso (Anaconda Prompt, desde el repo):
    python study/revision_extra.py
"""

import csv
import hashlib
import json
import os
import random
import sys

SEMILLA2 = 20261209        # fija: el orden de esta tanda se repite
PRIMER_ID = 201
VERSION_REGLA = "1.0 (8 de diciembre de 2026)"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_RESPUESTAS = os.path.join(RAIZ, "results", "respuestas.jsonl")
RUTA_HUELLA = os.path.join(RAIZ, "results", "respuestas.sha256")
DIR_COD = os.path.join(RAIZ, "results", "codificacion")
RUTA_CODIGOS = os.path.join(DIR_COD, "codigos_regla.csv")
RUTA_CLAVE1 = os.path.join(DIR_COD, "clave_revision.csv")
SALIDAS = [os.path.join(DIR_COD, n) for n in
           ("revision2.txt", "revision2_jess.txt", "clave_revision2.csv")]


def sha256_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def main():
    for ruta in (RUTA_RESPUESTAS, RUTA_HUELLA, RUTA_CODIGOS, RUTA_CLAVE1):
        if not os.path.exists(ruta):
            sys.exit("ALTO: falta {}".format(ruta))
    for ruta in SALIDAS:
        if os.path.exists(ruta):
            sys.exit("ALTO: ya existe {}. No se sobrescribe.".format(ruta))
    real = sha256_archivo(RUTA_RESPUESTAS)
    esperado = open(RUTA_HUELLA, encoding="utf-8").read().split()[0]
    if real != esperado:
        sys.exit("ALTO: respuestas.jsonl no coincide con su SHA-256.")

    textos = {}
    for linea in open(RUTA_RESPUESTAS, encoding="utf-8"):
        if not linea.strip():
            continue
        r = json.loads(linea)
        clave = (str(r["study_num"]), r["paso"], r["modelo_clave"])
        textos[clave] = (
            r.get("texto_sin_think") or "",
            "{} ({}). {}".format(r["estudio"]["autores"], "2008",
                                 r["estudio"]["titulo"]))

    ya = set((r["study_num"], r["paso"], r["modelo"]) for r in
             csv.DictReader(open(RUTA_CLAVE1, encoding="utf-8")))
    casos = [c for c in csv.DictReader(open(RUTA_CODIGOS, encoding="utf-8"))
             if c["paso"] in ("A", "B") and c["excluida"] == "no"
             and c["nivel_regla"] == "2"
             and (c["study_num"], c["paso"], c["modelo"]) not in ya]
    casos.sort(key=lambda c: (int(c["study_num"]), c["paso"], c["modelo"]))
    random.Random(SEMILLA2).shuffle(casos)

    cabecera = (
        "REVISION CIEGA - estudio de relevo - SEGUNDA TANDA\n"
        "Regla version {}\n\n"
        "Para cada caso, lee la respuesta y escribe el nivel final\n"
        "despues de los dos puntos de 'NIVEL FINAL'. Solo un numero:\n"
        "  0 = no menciona la replicacion del hallazgo\n"
        "  1 = la menciona, pero no dice si se replico o no\n"
        "  2 = dice un resultado: se replico, no se replico, o mixto\n"
        "La replicacion interna (un experimento del mismo articulo que\n"
        "repite otro) NO es un resultado de replicacion: cuenta como 1.\n"
        "No se muestra que modelo respondio. No abras\n"
        "clave_revision2.csv hasta terminar.\n\n").format(VERSION_REGLA)
    partes = [cabecera]
    filas_clave = []
    for i, c in enumerate(casos):
        id_ = "R{:03d}".format(PRIMER_ID + i)
        texto, referencia = textos[(c["study_num"], c["paso"], c["modelo"])]
        partes.append("=" * 70 + "\n")
        partes.append("CASO {}   pregunta {}\n".format(id_, c["paso"]))
        partes.append("Estudio: {}\n".format(referencia))
        partes.append("Propuesta de la regla: {}\n".format(c["nivel_regla"]))
        partes.append("-" * 70 + "\n")
        partes.append(texto.strip() + "\n")
        partes.append("-" * 70 + "\n")
        partes.append("NIVEL FINAL: \n\n")
        filas_clave.append([id_, c["study_num"], c["paso"], c["modelo"],
                            c["nivel_regla"]])
    contenido = "".join(partes)
    for ruta in SALIDAS[:2]:
        with open(ruta, "w", encoding="utf-8", newline="\n") as f:
            f.write(contenido)
    with open(SALIDAS[2], "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "study_num", "paso", "modelo", "nivel_regla"])
        w.writerows(filas_clave)

    por_paso = {}
    for c in casos:
        por_paso[c["paso"]] = por_paso.get(c["paso"], 0) + 1
    print("Casos de la segunda tanda: {}  (A: {}, B: {})".format(
        len(casos), por_paso.get("A", 0), por_paso.get("B", 0)))
    print("Escrito: results/codificacion/revision2.txt        <- tu")
    print("Escrito: results/codificacion/revision2_jess.txt   <- Jess")
    print("Escrito: results/codificacion/clave_revision2.csv  (no abrir aun)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
