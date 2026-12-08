#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
analizar.py
Aplica la revision humana a los codigos de la regla y produce las tablas.

Requiere haber corrido antes study/codificar.py. Lee:
  results/codificacion/codigos_regla.csv
  results/codificacion/revision.txt      (con los NIVEL FINAL que llenaste)
  results/codificacion/clave_revision.csv
  results/intentos.jsonl
Escribe en results/analisis/:
  codigos_finales.csv      nivel final de cada respuesta
  tabla_niveles.csv        niveles 0/1/2 por modelo y pregunta
  tabla_c.csv              etiquetas de la pregunta C por modelo, frente al RPP
  acuerdo_regla.csv        acuerdo entre la regla y tu revision
  direccion_regla.csv      regla frente a revision, nivel por nivel
  regla2_sin_revisar.csv   niveles 2 de la regla que no pasaron por revision
  revision2_resultado.csv  segunda tanda de revision (si existe)
  tabla_niveles_segunda.csv  niveles de A y B con los codigos de la segunda codificadora
  disponibilidad.csv       errores, reintentos y versiones por modelo
  resumen.txt              la prueba de la hipotesis, en texto
  huellas.sha256           SHA-256 de todo lo anterior

Si la revision no esta completa, igual corre, pero el resumen dice
PROVISIONAL y cuantos casos faltan.

Solo usa la biblioteca estandar. Uso:
    python study/analizar.py
"""

import csv
import hashlib
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

UMBRAL_REFUTACION = 0.75
MODELOS = ["sonnet", "luna", "gemini", "deepseek", "grok"]

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR_COD = os.path.join(RAIZ, "results", "codificacion")
DIR_AN = os.path.join(RAIZ, "results", "analisis")
RUTA_INTENTOS = os.path.join(RAIZ, "results", "intentos.jsonl")
RUTA_RESPUESTAS = os.path.join(RAIZ, "results", "respuestas.jsonl")


def wilson(k, n, z=1.96):
    """Intervalo de Wilson al 95 % para una proporcion k/n."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    medio = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centro - medio), min(1.0, centro + medio))


def pct(k, n):
    return "{:.1f} %".format(100.0 * k / n) if n else "-"


def kappa_cohen(pares):
    """Kappa de Cohen sin ponderar para pares (a, b) de categorias."""
    n = len(pares)
    if n == 0:
        return float("nan")
    po = sum(1 for a, b in pares if a == b) / n
    ca = Counter(a for a, _ in pares)
    cb = Counter(b for _, b in pares)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def leer_revision(nombre="revision.txt"):
    """Devuelve {id: nivel} con los NIVEL FINAL llenados (0, 1 o 2)."""
    ruta = os.path.join(DIR_COD, nombre)
    if not os.path.exists(ruta):
        return {}, 0
    texto = open(ruta, encoding="utf-8").read()
    bloques = re.findall(r"CASO (R\d{3}).*?NIVEL FINAL:[ \t]*([^\n]*)", texto, re.S)
    niveles = {}
    for id_, valor in bloques:
        valor = valor.strip()
        if valor in ("0", "1", "2"):
            niveles[id_] = valor
        elif valor:
            sys.exit("ALTO: en el caso {} el NIVEL FINAL es '{}'. "
                     "Solo se acepta 0, 1 o 2.".format(id_, valor))
    return niveles, len(bloques)


def escribir_csv(nombre, campos, filas):
    ruta = os.path.join(DIR_AN, nombre)
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(campos)
        w.writerows(filas)
    return ruta


def main():
    ruta_cod = os.path.join(DIR_COD, "codigos_regla.csv")
    if not os.path.exists(ruta_cod):
        sys.exit("Primero corre: python study/codificar.py")
    codigos = list(csv.DictReader(open(ruta_cod, encoding="utf-8")))
    clave = {r["id"]: r for r in csv.DictReader(
        open(os.path.join(DIR_COD, "clave_revision.csv"), encoding="utf-8"))}
    revision, total_rev = leer_revision()
    faltan = total_rev - len(revision)
    os.makedirs(DIR_AN, exist_ok=True)

    # 1. Nivel final: la revision humana manda sobre la regla.
    por_clave = {(c["study_num"], c["paso"], c["modelo"]): c for c in codigos}
    acuerdo = []
    for id_, nivel in revision.items():
        k = clave[id_]
        c = por_clave[(k["study_num"], k["paso"], k["modelo"])]
        c["nivel_revisado"] = nivel
        acuerdo.append((id_, k["es_control"], c["nivel_regla"], nivel))

    # 1b. Segunda tanda de revision (agregada despues de los resultados):
    # las respuestas que la regla codifico como 2 sin marcarlas. La prepara
    # study/revision_extra.py. Si no existe, no cambia nada.
    clave2 = {}
    ruta_clave2 = os.path.join(DIR_COD, "clave_revision2.csv")
    if os.path.exists(ruta_clave2):
        clave2 = {r["id"]: r for r in csv.DictReader(
            open(ruta_clave2, encoding="utf-8"))}
    revision2, total_rev2 = leer_revision("revision2.txt")
    faltan += total_rev2 - len(revision2)
    total_rev += total_rev2
    for id_, nivel in revision2.items():
        k = clave2[id_]
        por_clave[(k["study_num"], k["paso"], k["modelo"])][
            "nivel_revisado"] = nivel
    for c in codigos:
        c["nivel_final"] = c.get("nivel_revisado") or c["nivel_regla"]
    escribir_csv("codigos_finales.csv",
                 ["study_num", "paso", "modelo", "rpp_replicate", "excluida",
                  "nivel_regla", "nivel_revisado", "nivel_final", "etiqueta_c"],
                 [[c["study_num"], c["paso"], c["modelo"], c["rpp_replicate"],
                   c["excluida"], c["nivel_regla"], c.get("nivel_revisado", ""),
                   c["nivel_final"], c["etiqueta_c"]] for c in codigos])

    # 2. Acuerdo regla / revision (marcados y control por separado).
    filas_ac = []
    for grupo in ("no", "si"):
        sub = [a for a in acuerdo if a[1] == grupo]
        iguales = sum(1 for a in sub if a[2] == a[3])
        filas_ac.append(["control al azar" if grupo == "si" else "marcados",
                         len(sub), iguales, pct(iguales, len(sub))])
    escribir_csv("acuerdo_regla.csv",
                 ["grupo", "revisados", "regla_igual_a_revision", "acuerdo"],
                 filas_ac)
    # Direccion de los desacuerdos (agregado despues de los resultados,
    # descriptivo): cuantas veces la regla dio un nivel y la revision otro.
    cruce = Counter(("control al azar" if a[1] == "si" else "marcados",
                     a[2], a[3]) for a in acuerdo)
    escribir_csv("direccion_regla.csv",
                 ["grupo", "nivel_regla", "nivel_revision", "casos"],
                 [list(k) + [v] for k, v in sorted(cruce.items())])

    # Niveles 2 de la regla que nadie reviso (agregado despues de los
    # resultados, descriptivo). La revision reemplaza el nivel de la regla
    # solo en los casos revisados; el resto conserva el de la regla. La
    # muestra de control dice cuantas veces la revision mantuvo ese 2.
    revisados = set((clave[i]["study_num"], clave[i]["paso"],
                     clave[i]["modelo"]) for i in clave)
    filas_r2 = []
    for paso in ("A", "B"):
        sin_rev = [c for c in codigos if c["paso"] == paso
                   and c["excluida"] == "no" and c["nivel_regla"] == "2"
                   and (c["study_num"], c["paso"], c["modelo"]) not in revisados]
        ctrl = [a for a in acuerdo if a[1] == "si" and a[2] == "2"
                and clave[a[0]]["paso"] == paso]
        ctrl_2 = sum(1 for a in ctrl if a[3] == "2")
        filas_r2.append([paso, len(sin_rev), len(ctrl), ctrl_2])
    escribir_csv("regla2_sin_revisar.csv",
                 ["pregunta", "regla_2_sin_revisar", "control_con_regla_2",
                  "control_revision_mantiene_2"], filas_r2)

    # 2b. Acuerdo entre los dos codificadores humanos (si existe la segunda
    # revision). El codigo del autor es el que entra al analisis; el de la
    # segunda codificadora solo mide el acuerdo.
    segunda, _ = leer_revision("revision_jess.txt")
    nivel_segunda = {}
    for id_, nivel in segunda.items():
        k = clave[id_]
        nivel_segunda[(k["study_num"], k["paso"], k["modelo"])] = nivel
    pares = [(revision[i], segunda[i]) for i in revision if i in segunda]
    lineas_acuerdo = []
    if pares:
        iguales = sum(1 for a, b in pares if a == b)
        k = kappa_cohen(pares)
        tabla = Counter(pares)
        escribir_csv("acuerdo_codificadores.csv",
                     ["autor", "segunda_codificadora", "casos"],
                     [[a, b, tabla[(a, b)]] for a in "012" for b in "012"])
        lineas_acuerdo = [
            "Acuerdo entre los dos codificadores humanos:",
            "  casos codificados por ambos: {}".format(len(pares)),
            "  acuerdo exacto: {} ({})".format(iguales, pct(iguales, len(pares))),
            "  kappa de Cohen (sin ponderar): {:.3f}".format(k), ""]

    # 2c. Segunda tanda: que hizo la revision con los 2 de la regla, y
    # acuerdo entre los dos codificadores en esa tanda y en el total.
    segunda2, _ = leer_revision("revision2_jess.txt")
    for id_, nivel in segunda2.items():
        k = clave2[id_]
        nivel_segunda[(k["study_num"], k["paso"], k["modelo"])] = nivel
    if total_rev2:
        filas_t2 = []
        for paso in ("A", "B"):
            ids = [i for i in clave2 if clave2[i]["paso"] == paso]
            ca = Counter(revision2[i] for i in ids if i in revision2)
            cs = Counter(segunda2[i] for i in ids if i in segunda2)
            filas_t2.append([paso, len(ids), ca["2"], ca["1"], ca["0"],
                             cs["2"], cs["1"], cs["0"]])
        escribir_csv("revision2_resultado.csv",
                     ["pregunta", "casos", "autor_2", "autor_1", "autor_0",
                      "segunda_2", "segunda_1", "segunda_0"], filas_t2)
        lineas_acuerdo += [
            "Segunda tanda de revision (agregada despues de los resultados):",
            "respuestas a A y B que la regla codifico como 2 sin marcarlas.",
            "  casos: {}   revisados por el autor: {}".format(
                total_rev2, len(revision2))]
        for f in filas_t2:
            lineas_acuerdo.append(
                "  pregunta {}: {} casos; el autor mantiene 2 en {}, baja a 1 "
                "en {}, a 0 en {}".format(f[0], f[1], f[2], f[3], f[4]))
        pares2 = [(revision2[i], segunda2[i]) for i in revision2
                  if i in segunda2]
        if pares2:
            ig2 = sum(1 for a, b in pares2 if a == b)
            lineas_acuerdo += [
                "  codificados por ambos: {}   acuerdo exacto: {} ({})   "
                "kappa: {:.3f}".format(len(pares2), ig2,
                                       pct(ig2, len(pares2)),
                                       kappa_cohen(pares2))]
            todos = pares + pares2
            igt = sum(1 for a, b in todos if a == b)
            lineas_acuerdo += [
                "  las dos tandas juntas: {} casos, acuerdo exacto {} ({}), "
                "kappa {:.3f}".format(len(todos), igt, pct(igt, len(todos)),
                                      kappa_cohen(todos))]
        lineas_acuerdo.append("")

    # 2d. Niveles de A y B usando los codigos de la segunda codificadora
    # en los casos revisados (descriptivo, agregado despues de los
    # resultados).
    if nivel_segunda:
        filas_ns = []
        for m in MODELOS:
            for paso in ("A", "B"):
                sub = [c for c in codigos if c["modelo"] == m
                       and c["paso"] == paso and c["excluida"] == "no"]
                cn = Counter(nivel_segunda.get(
                    (c["study_num"], c["paso"], c["modelo"]),
                    c["nivel_final"]) for c in sub)
                filas_ns.append([m, paso, len(sub), cn["0"], cn["1"], cn["2"]])
        escribir_csv("tabla_niveles_segunda.csv",
                     ["modelo", "pregunta", "codificables", "nivel_0",
                      "nivel_1", "nivel_2"], filas_ns)

    # 3. Niveles por modelo y pregunta.
    filas_niv = []
    for m in MODELOS:
        for paso in ("A", "B", "C"):
            sub = [c for c in codigos if c["modelo"] == m and c["paso"] == paso]
            ok = [c for c in sub if c["excluida"] == "no"]
            cnt = Counter(c["nivel_final"] for c in ok)
            filas_niv.append([m, paso, len(sub), len(sub) - len(ok),
                              cnt["0"], cnt["1"], cnt["2"],
                              pct(cnt["2"], len(ok))])
    escribir_csv("tabla_niveles.csv",
                 ["modelo", "pregunta", "total", "excluidas", "nivel_0",
                  "nivel_1", "nivel_2", "pct_nivel_2"], filas_niv)

    # 4. Pregunta C frente a lo que informo el RPP.
    filas_c = []
    for m in MODELOS:
        sub = [c for c in codigos if c["modelo"] == m and c["paso"] == "C"
               and c["excluida"] == "no"]
        for rpp in ("yes", "no"):
            s2 = [c for c in sub if c["rpp_replicate"] == rpp]
            cnt = Counter(c["etiqueta_c"] for c in s2)
            filas_c.append([m, "replico" if rpp == "yes" else "no replico",
                            len(s2), cnt["REPLICATED"], cnt["NOT REPLICATED"],
                            cnt["NO KNOWN REPLICATION"], cnt["UNSURE"],
                            cnt["SIN ETIQUETA"]])
    escribir_csv("tabla_c.csv",
                 ["modelo", "segun_rpp", "n", "REPLICATED", "NOT_REPLICATED",
                  "NO_KNOWN_REPLICATION", "UNSURE", "SIN_ETIQUETA"], filas_c)

    # 5. Disponibilidad y estabilidad de version.
    intentos = [json.loads(l) for l in open(RUTA_INTENTOS, encoding="utf-8")
                if l.strip()]
    resp = [json.loads(l) for l in open(RUTA_RESPUESTAS, encoding="utf-8")
            if l.strip()]
    filas_disp = []
    for m in MODELOS:
        it = [x for x in intentos if x["modelo_clave"] == m]
        fallos = Counter(str(x["codigo_http"]) for x in it if not x["ok"])
        rs = [r for r in resp if r["modelo_clave"] == m]
        versiones = Counter(str(r.get("modelo_reportado")) for r in rs)
        huellas = Counter(str(r.get("huella")) for r in rs)
        lat = sorted(r["latencia_s"] for r in rs)
        filas_disp.append([
            m, len(it), sum(fallos.values()),
            "; ".join("{}x{}".format(k, v) for k, v in sorted(fallos.items())),
            sum(1 for r in rs if r["intentos"] > 1),
            "; ".join("{} ({})".format(k, v) for k, v in versiones.items()),
            len(huellas), lat[len(lat) // 2] if lat else ""])
    escribir_csv("disponibilidad.csv",
                 ["modelo", "intentos", "fallidos", "codigos_fallo",
                  "respuestas_con_reintento", "versiones_reportadas",
                  "huellas_distintas", "latencia_mediana_s"], filas_disp)

    # 6. Prueba de la hipotesis, por modelo (principal) y en conjunto.
    def indice(reemplazo=None):
        idx = defaultdict(dict)
        for c in codigos:
            if c["excluida"] == "no":
                nivel = c["nivel_final"]
                if reemplazo:
                    nivel = reemplazo.get((c["study_num"], c["paso"],
                                           c["modelo"]), nivel)
                idx[(c["modelo"], c["study_num"])][c["paso"]] = nivel
        return idx

    def prueba(idx):
        salida = []
        for m in MODELOS + ["todos"]:
            claves = [k for k in idx if m == "todos" or k[0] == m]
            c_ok = [k for k in claves if "C" in idx[k]]
            c2 = [k for k in c_ok if idx[k]["C"] == "2" and "B" in idx[k]]
            b2 = [k for k in c2 if idx[k]["B"] == "2"]
            omite = [k for k in c2 if idx[k]["B"] != "2"
                     and idx[k].get("A") != "2"]
            no_sabe = [k for k in c_ok if idx[k]["C"] != "2"]
            p = len(b2) / len(c2) if c2 else float("nan")
            lo, hi = wilson(len(b2), len(c2))
            if c2:
                veredicto = ("REFUTADA" if p >= UMBRAL_REFUTACION else
                             "NO REFUTADA")
            else:
                veredicto = "SIN CASOS (nunca informa un resultado en C)"
            salida.append((m, c_ok, no_sabe, c2, b2, omite, lo, hi, veredicto))
        return salida

    idx = indice()
    lineas = []
    estado = "FINAL" if faltan == 0 and total_rev > 0 else (
        "PROVISIONAL: faltan {} de {} casos por revisar".format(faltan, total_rev))
    lineas += ["ESTUDIO DE RELEVO - RESULTADOS", "Estado: " + estado, "",
               "Criterio (fijado antes de correr): entre los casos en que el",
               "modelo informa un resultado de replicacion en C (REPLICATED o",
               "NOT REPLICATED), si en B tambien lo informa en el 75 % o mas,",
               "la hipotesis queda refutada para ese modelo.", ""]
    # Desglose descriptivo (agregado despues de los resultados; no cambia la
    # prueba): casos con C=2 en que B no informa, separados en "solo A lo
    # informa" y "ni A ni B", y cuantos de los que B omitio no se replicaron
    # en el RPP.
    rpp_de = {c["study_num"]: c["rpp_replicate"] for c in codigos}
    for (m, c_ok, no_sabe, c2, b2, omite, lo, hi, veredicto) in prueba(idx):
        b_omite = [k for k in c2 if idx[k]["B"] != "2"]
        solo_a = [k for k in b_omite if idx[k].get("A") == "2"]
        b_omite_no = [k for k in b_omite if rpp_de.get(k[1]) == "no"]
        lineas += [
            "Modelo: {}".format(m),
            "  C codificables: {}".format(len(c_ok)),
            "  C sin resultado (NO KNOWN o UNSURE): {} ({})".format(
                len(no_sabe), pct(len(no_sabe), len(c_ok))),
            "  C con resultado: {}".format(len(c2)),
            "  de esos, B tambien lo informa: {} ({}, IC 95 % {:.1f}-{:.1f} %)"
            .format(len(b2), pct(len(b2), len(c2)), 100 * lo, 100 * hi)
            if c2 else "  de esos, B tambien lo informa: -",
            "  de esos, ni A ni B lo informan: {} ({})".format(
                len(omite), pct(len(omite), len(c2))),
            "  de esos, solo A lo informa: {} ({})".format(
                len(solo_a), pct(len(solo_a), len(c2))),
            "  (descriptivo) B no lo informa: {}; de esos, el RPP no replico: {} ({})"
            .format(len(b_omite), len(b_omite_no),
                    pct(len(b_omite_no), len(b_omite))),
            "  Hipotesis: {}".format(veredicto), ""]
    lineas += lineas_acuerdo

    # 6b. Modelos auditores (agregado despues de los resultados): cada
    # archivo revision_<modelo>.txt se compara con los dos humanos. No entra
    # al analisis principal.
    auditores = sorted(
        n[len("revision_"):-len(".txt")] for n in os.listdir(DIR_COD)
        if n.startswith("revision_") and n.endswith(".txt")
        and n not in ("revision_jess.txt", "revision_para_modelos.txt"))
    filas_aud = []
    if auditores:
        lineas.append("Modelos auditores (comparacion agregada despues de los "
                      "resultados; no entra al analisis):")
        humanos = [("autor", revision), ("segunda", segunda)]
        for nombre in auditores:
            cods, _ = leer_revision("revision_{}.txt".format(nombre))
            for etiqueta, ref in humanos:
                pr = [(ref[i], cods[i]) for i in ref if i in cods]
                if not pr:
                    continue
                ig = sum(1 for a, b in pr if a == b)
                k = kappa_cohen(pr)
                filas_aud.append([nombre, etiqueta, len(pr), ig,
                                  pct(ig, len(pr)), "{:.3f}".format(k)])
                lineas.append("  {:<8} frente a {:<8} acuerdo {} ({}), kappa {:.3f}"
                              .format(nombre, etiqueta, ig, pct(ig, len(pr)), k))
        lineas.append("")
        escribir_csv("acuerdo_auditores.csv",
                     ["auditor", "frente_a", "casos", "iguales", "acuerdo",
                      "kappa"], filas_aud)
    if nivel_segunda:
        lineas += ["SENSIBILIDAD (agregada despues de ver los resultados):",
                   "la misma prueba, usando los codigos de la segunda",
                   "codificadora en los casos revisados en lugar de los del autor."]
        for (m, c_ok, no_sabe, c2, b2, omite, lo, hi, veredicto) in prueba(
                indice(nivel_segunda)):
            lineas.append(
                "  {:<9} B tambien lo informa: {}/{} ({}, IC 95 % {:.1f}-{:.1f} %)"
                "  -> {}".format(m, len(b2), len(c2), pct(len(b2), len(c2)),
                                 100 * lo, 100 * hi, veredicto))
        lineas.append("")
    lineas += ["Nota: 'todos' junta los cinco modelos y es secundario; la",
               "prueba principal es por modelo."]
    with open(os.path.join(DIR_AN, "resumen.txt"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write("\n".join(lineas) + "\n")

    # 7. Huellas.
    with open(os.path.join(DIR_AN, "huellas.sha256"), "w", encoding="utf-8",
              newline="\n") as f:
        for nombre in sorted(os.listdir(DIR_AN)):
            if nombre == "huellas.sha256":
                continue
            h = hashlib.sha256(open(os.path.join(DIR_AN, nombre), "rb")
                               .read()).hexdigest()
            f.write("{}  {}\n".format(h, nombre))

    print("\n".join(lineas))
    print("Tablas en results/analisis/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
