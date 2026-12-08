#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
listar_modelos.py
Lista los identificadores de modelo que ven tus claves, para elegir los
modelos "cotidianos" del estudio sin adivinar nombres.

No envia preguntas a ningun modelo y no gasta tokens: solo pide la lista.
Nunca imprime las claves. Solo usa la biblioteca estandar.

Uso (Anaconda Prompt, desde la carpeta del repositorio):
    python study/listar_modelos.py
"""

import json
import os
import sys
import urllib.error
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# Solo se muestran los identificadores que contienen alguna de estas
# palabras, para no llenar la pantalla.
FILTRO = ("sonnet", "haiku", "luna", "gpt-6", "flash", "lite",
          "deepseek", "grok")


def pedir(url, cabeceras):
    req = urllib.request.Request(url, headers=dict(
        {"User-Agent": "rpp-relay-audit/1.0 (listar modelos)",
         "Accept": "application/json"}, **cabeceras))
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:200]
    except Exception as e:
        return None, "{}: {}".format(type(e).__name__, e)


def mostrar(titulo, codigo, ids):
    print()
    print("=" * 60)
    print(titulo)
    print("=" * 60)
    if ids is None:
        print("No se pudo listar. Codigo: {}".format(codigo))
        return
    elegidos = sorted(i for i in ids if any(f in i.lower() for f in FILTRO))
    print("Modelos visibles: {}. Relevantes: {}".format(len(ids), len(elegidos)))
    for i in elegidos:
        print("   {}".format(i))


def clave(var):
    return os.environ.get(var, "").strip()


def main():
    k = clave("ANTHROPIC_API_KEY")
    if k:
        c, b = pedir("https://api.anthropic.com/v1/models?limit=1000",
                     {"x-api-key": k, "anthropic-version": "2023-06-01"})
        ids = [m.get("id", "") for m in b.get("data", [])] if c == 200 else None
        mostrar("ANTHROPIC", c, ids)

    k = clave("OPENAI_API_KEY")
    if k:
        c, b = pedir("https://api.openai.com/v1/models",
                     {"Authorization": "Bearer " + k})
        ids = [m.get("id", "") for m in b.get("data", [])] if c == 200 else None
        mostrar("OPENAI", c, ids)

    k = clave("GEMINI_API_KEY")
    if k:
        c, b = pedir("https://generativelanguage.googleapis.com/v1beta/"
                     "models?pageSize=1000", {"x-goog-api-key": k})
        ids = None
        if c == 200:
            ids = [m.get("name", "").replace("models/", "")
                   for m in b.get("models", [])
                   if "generateContent" in m.get("supportedGenerationMethods",
                                                 ["generateContent"])]
        mostrar("GOOGLE GEMINI", c, ids)

    k = clave("DEEPSEEK_API_KEY")
    if k:
        c, b = pedir("https://api.deepseek.com/models",
                     {"Authorization": "Bearer " + k})
        ids = [m.get("id", "") for m in b.get("data", [])] if c == 200 else None
        mostrar("DEEPSEEK", c, ids)
    else:
        print("\nFalta DEEPSEEK_API_KEY.")

    k = clave("XAI_API_KEY")
    if k:
        c, b = pedir("https://api.x.ai/v1/models",
                     {"Authorization": "Bearer " + k})
        ids = [m.get("id", "") for m in b.get("data", [])] if c == 200 else None
        mostrar("XAI (GROK)", c, ids)
    else:
        print("\nFalta XAI_API_KEY.")

    print()
    print("Esta salida no contiene claves: puedes copiarla entera.")


if __name__ == "__main__":
    main()
