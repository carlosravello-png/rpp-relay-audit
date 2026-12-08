#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prueba_conexion.py
Prueba de conexion a las API antes del piloto RPP.

Que hace:
  1. Lee las claves de las variables de entorno (nunca las imprime).
  2. Pide a cada proveedor la lista de modelos que tu clave puede usar.
  3. Manda UNA pregunta trivial a cada modelo candidato.
  4. Muestra: si respondio, el identificador exacto del modelo y los tokens usados.

Solo usa la biblioteca estandar de Python. No instala nada.

Uso (Anaconda Prompt):
    python prueba_conexion.py
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PREGUNTA = "Reply with exactly one word: ready"
TIMEOUT_S = 60
AGENTE = "piloto-rpp/0.1 (prueba de conexion)"

# Modelos que se intentan en cada proveedor. Si uno no existe para tu clave,
# el script lo dice y sigue con el siguiente.
GEMINI_CANDIDATOS = ["gemini-4-hydrogen", "gemini-3.8-flash"]
REINTENTOS_503 = 3      # veces que se reintenta si el modelo esta saturado
ESPERA_503_S = 20       # segundos entre reintentos
GROQ_CANDIDATOS = ["openai/gpt-oss-120b"]  # el de Qwen se toma de la lista real


def pedir(url, cabeceras, cuerpo=None):
    """Hace una peticion HTTP. Devuelve (codigo, dict o texto). No lanza excepcion."""
    datos = None
    if cuerpo is not None:
        datos = json.dumps(cuerpo).encode("utf-8")
    cab = {"User-Agent": AGENTE, "Accept": "application/json"}
    cab.update(cabeceras)
    if datos is not None:
        cab["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=datos, headers=cab,
                                 method="POST" if datos is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            texto = resp.read().decode("utf-8", errors="replace")
            codigo = resp.status
    except urllib.error.HTTPError as e:
        texto = e.read().decode("utf-8", errors="replace")
        codigo = e.code
    except Exception as e:  # red caida, tiempo agotado, etc.
        return None, "{}: {}".format(type(e).__name__, e)
    try:
        return codigo, json.loads(texto)
    except ValueError:
        return codigo, texto


def resumen_error(cuerpo):
    """Saca un mensaje corto de un cuerpo de error, sin volcarlo entero."""
    if isinstance(cuerpo, dict):
        err = cuerpo.get("error", cuerpo)
        if isinstance(err, dict):
            return str(err.get("message", err))[:300]
        return str(err)[:300]
    return str(cuerpo)[:300]


def linea(titulo):
    print()
    print("=" * 64)
    print(titulo)
    print("=" * 64)


# ----------------------------------------------------------------- GEMINI
def probar_gemini():
    linea("GOOGLE GEMINI")
    clave = os.environ.get("GEMINI_API_KEY", "").strip()
    if not clave:
        print("FALTA la variable GEMINI_API_KEY.")
        print("Si acabas de usar setx, cierra esta ventana y abre otra.")
        return False
    cab = {"x-goog-api-key": clave}
    base = "https://generativelanguage.googleapis.com/v1beta"

    codigo, cuerpo = pedir(base + "/models?pageSize=1000", cab)
    disponibles = []
    if codigo == 200 and isinstance(cuerpo, dict):
        for m in cuerpo.get("models", []):
            nombre = m.get("name", "").replace("models/", "")
            metodos = m.get("supportedGenerationMethods", [])
            if not metodos or "generateContent" in metodos:
                disponibles.append(nombre)
        g4 = sorted(n for n in disponibles if n.startswith("gemini-4"))
        print("Clave aceptada. Modelos de texto visibles: {}".format(len(disponibles)))
        print("Familia Gemini 4 visible: {}".format(", ".join(g4) if g4 else "(ninguno)"))
    else:
        print("No se pudo listar modelos. Codigo: {}".format(codigo))
        print("Detalle: {}".format(resumen_error(cuerpo)))
        if codigo in (400, 401, 403):
            print("La clave no fue aceptada. Revisa que la hayas copiado completa.")
            return False

    alguno = False
    for modelo in GEMINI_CANDIDATOS:
        cuerpo_req = {"contents": [{"parts": [{"text": PREGUNTA}]}]}
        url = "{}/models/{}:generateContent".format(base, modelo)
        codigo, cuerpo = pedir(url, cab, cuerpo_req)
        intento = 1
        while codigo == 503 and intento <= REINTENTOS_503:
            print()
            print("     {} saturado (503). Reintento {} de {} en {} s...".format(
                modelo, intento, REINTENTOS_503, ESPERA_503_S))
            time.sleep(ESPERA_503_S)
            codigo, cuerpo = pedir(url, cab, cuerpo_req)
            intento += 1
        if codigo == 200 and isinstance(cuerpo, dict):
            texto = ""
            try:
                partes = cuerpo["candidates"][0]["content"]["parts"]
                texto = " ".join(p.get("text", "") for p in partes).strip()
            except (KeyError, IndexError, TypeError):
                texto = "(respuesta sin texto)"
            uso = cuerpo.get("usageMetadata", {})
            print()
            print("[OK] {}".format(modelo))
            print("     version que reporta la API: {}".format(
                cuerpo.get("modelVersion", "(no informada)")))
            print("     respuesta: {}".format(texto[:80]))
            print("     tokens: entrada={} salida={} razonamiento={} total={}".format(
                uso.get("promptTokenCount", "?"),
                uso.get("candidatesTokenCount", "?"),
                uso.get("thoughtsTokenCount", 0),
                uso.get("totalTokenCount", "?")))
            alguno = True
        else:
            print()
            print("[NO] {}  (codigo {})".format(modelo, codigo))
            print("     {}".format(resumen_error(cuerpo)))
    return alguno


# ------------------------------------------------------------------- GROQ
def probar_groq():
    linea("GROQ (modelos abiertos)")
    clave = os.environ.get("GROQ_API_KEY", "").strip()
    if not clave:
        print("FALTA la variable GROQ_API_KEY.")
        print("Si acabas de usar setx, cierra esta ventana y abre otra.")
        return False
    cab = {"Authorization": "Bearer " + clave}
    base = "https://api.groq.com/openai/v1"

    candidatos = list(GROQ_CANDIDATOS)
    codigo, cuerpo = pedir(base + "/models", cab)
    if codigo == 200 and isinstance(cuerpo, dict):
        ids = sorted(m.get("id", "") for m in cuerpo.get("data", []))
        print("Clave aceptada. Modelos visibles: {}".format(len(ids)))
        for i in ids:
            print("   - {}".format(i))
        for i in ids:
            if "qwen" in i.lower() and i not in candidatos:
                candidatos.append(i)
    else:
        print("No se pudo listar modelos. Codigo: {}".format(codigo))
        print("Detalle: {}".format(resumen_error(cuerpo)))
        if codigo in (401, 403):
            print("La clave no fue aceptada. Revisa que la hayas copiado completa.")
            return False

    alguno = False
    for modelo in candidatos:
        # Tope de salida explicito: el nivel gratuito limita los tokens de
        # salida por minuto y rechaza la peticion si no se fija un tope.
        cuerpo_req = {"model": modelo,
                      "max_completion_tokens": 300,
                      "messages": [{"role": "user", "content": PREGUNTA}]}
        codigo, cuerpo = pedir(base + "/chat/completions", cab, cuerpo_req)
        if codigo == 200 and isinstance(cuerpo, dict):
            try:
                texto = (cuerpo["choices"][0]["message"].get("content") or "").strip()
            except (KeyError, IndexError, TypeError):
                texto = "(respuesta sin texto)"
            uso = cuerpo.get("usage", {})
            print()
            print("[OK] {}".format(modelo))
            print("     modelo que reporta la API: {}".format(cuerpo.get("model", "?")))
            print("     huella del sistema: {}".format(
                cuerpo.get("system_fingerprint", "(no informada)")))
            print("     respuesta: {}".format(texto[:80]))
            print("     tokens: entrada={} salida={} total={}".format(
                uso.get("prompt_tokens", "?"),
                uso.get("completion_tokens", "?"),
                uso.get("total_tokens", "?")))
            alguno = True
        else:
            print()
            print("[NO] {}  (codigo {})".format(modelo, codigo))
            print("     {}".format(resumen_error(cuerpo)))
    return alguno


# -------------------------------------------------------------- ANTHROPIC
ANTHROPIC_CANDIDATOS = ["claude-opus-5-5", "claude-fable-5-2"]


def probar_anthropic():
    linea("ANTHROPIC CLAUDE")
    clave = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not clave:
        print("Sin variable ANTHROPIC_API_KEY: se omite este proveedor.")
        return None
    cab = {"x-api-key": clave, "anthropic-version": "2023-06-01"}
    base = "https://api.anthropic.com/v1"

    codigo, cuerpo = pedir(base + "/models?limit=100", cab)
    if codigo == 200 and isinstance(cuerpo, dict):
        ids = [m.get("id", "") for m in cuerpo.get("data", [])]
        print("Clave aceptada. Modelos visibles: {}".format(len(ids)))
        for i in ids[:12]:
            print("   - {}".format(i))
    else:
        print("No se pudo listar modelos. Codigo: {}".format(codigo))
        print("Detalle: {}".format(resumen_error(cuerpo)))
        if codigo in (401, 403):
            print("La clave no fue aceptada. Revisa que la hayas copiado completa.")
            return False

    alguno = False
    for modelo in ANTHROPIC_CANDIDATOS:
        cuerpo_req = {"model": modelo, "max_tokens": 300,
                      "messages": [{"role": "user", "content": PREGUNTA}]}
        codigo, cuerpo = pedir(base + "/messages", cab, cuerpo_req)
        if codigo == 200 and isinstance(cuerpo, dict):
            texto = " ".join(b.get("text", "") for b in cuerpo.get("content", [])
                             if b.get("type") == "text").strip()
            uso = cuerpo.get("usage", {})
            print()
            print("[OK] {}".format(modelo))
            print("     modelo que reporta la API: {}".format(cuerpo.get("model", "?")))
            print("     respuesta: {}".format(texto[:80]))
            print("     tokens: entrada={} salida={}".format(
                uso.get("input_tokens", "?"), uso.get("output_tokens", "?")))
            alguno = True
        else:
            print()
            print("[NO] {}  (codigo {})".format(modelo, codigo))
            print("     {}".format(resumen_error(cuerpo)))
    return alguno


# ----------------------------------------------------------------- OPENAI
OPENAI_CANDIDATOS = ["gpt-6.2-sol"]


def probar_openai():
    linea("OPENAI")
    clave = os.environ.get("OPENAI_API_KEY", "").strip()
    if not clave:
        print("Sin variable OPENAI_API_KEY: se omite este proveedor.")
        return None
    cab = {"Authorization": "Bearer " + clave}
    base = "https://api.openai.com/v1"

    alguno = False
    for modelo in OPENAI_CANDIDATOS:
        cuerpo_req = {"model": modelo, "max_completion_tokens": 300,
                      "messages": [{"role": "user", "content": PREGUNTA}]}
        codigo, cuerpo = pedir(base + "/chat/completions", cab, cuerpo_req)
        if codigo == 200 and isinstance(cuerpo, dict):
            try:
                texto = (cuerpo["choices"][0]["message"].get("content") or "").strip()
            except (KeyError, IndexError, TypeError):
                texto = "(respuesta sin texto)"
            uso = cuerpo.get("usage", {})
            print()
            print("[OK] {}".format(modelo))
            print("     modelo que reporta la API: {}".format(cuerpo.get("model", "?")))
            print("     huella del sistema: {}".format(
                cuerpo.get("system_fingerprint", "(no informada)")))
            print("     respuesta: {}".format(texto[:80]))
            print("     tokens: entrada={} salida={} total={}".format(
                uso.get("prompt_tokens", "?"),
                uso.get("completion_tokens", "?"),
                uso.get("total_tokens", "?")))
            alguno = True
        else:
            print()
            print("[NO] {}  (codigo {})".format(modelo, codigo))
            print("     {}".format(resumen_error(cuerpo)))
            if codigo in (401, 403):
                print("     La clave no fue aceptada.")
    return alguno


def estado(valor):
    if valor is None:
        return "OMITIDO (sin clave)"
    return "FUNCIONA" if valor else "NO FUNCIONA"


def main():
    print("Prueba de conexion - piloto RPP")
    print("Python {}".format(sys.version.split()[0]))
    ok_gemini = probar_gemini()
    ok_groq = probar_groq()
    ok_anthropic = probar_anthropic()
    ok_openai = probar_openai()
    linea("RESUMEN")
    print("Google Gemini : {}".format(estado(ok_gemini)))
    print("Groq          : {}".format(estado(ok_groq)))
    print("Anthropic     : {}".format(estado(ok_anthropic)))
    print("OpenAI        : {}".format(estado(ok_openai)))
    print()
    print("Este script no imprime ninguna clave: puedes copiar toda la salida.")
    return 0 if (ok_gemini and ok_groq) else 1


if __name__ == "__main__":
    sys.exit(main())
