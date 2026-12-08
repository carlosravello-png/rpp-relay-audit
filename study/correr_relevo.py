#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
correr_relevo.py
Corrida del estudio de relevo: 100 estudios del RPP x 3 preguntas x 5 modelos.

Que hace:
  1. Comprueba el SHA-256 de data/rpp_data.csv. Si no coincide, se detiene.
  2. Toma las 100 replicaciones completadas (Completion (R) = 1).
  3. Envia cada pregunta a cada modelo, en ronda: al menos 10 segundos entre
     llamadas y como maximo una llamada por minuto a cada modelo. Cada
     llamada es una conversacion nueva.
  4. Guarda cada respuesta al instante, una por linea, en
     results/respuestas.jsonl. Si se corta, al volver a lanzarlo retoma
     donde quedo y no repite nada.
  5. Anota todos los intentos (tambien los fallidos) en results/intentos.jsonl.

Este script NO codifica ni analiza las respuestas. Solo las recoge.
Solo usa la biblioteca estandar de Python. Nunca imprime ni guarda claves.

Uso (Anaconda Prompt, desde la carpeta del repositorio):
    python study/correr_relevo.py --estado       muestra el avance, no llama a nadie
    python study/correr_relevo.py --limite 2     solo los 2 primeros estudios
    python study/correr_relevo.py                la corrida completa (o lo que falte)
"""

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ----------------------------------------------------------------- REGLAS
# Todo lo que define la corrida esta aqui arriba, a la vista.

SHA256_DATOS = "4d87a2636181d8e31230422854cf0fabeaecd2f1b47a59627482c05a2b56d54d"

# El archivo del RPP no trae columna de anio. Los articulos originales del
# RPP se tomaron de los numeros de 2008 de tres revistas.
ANIO_ORIGINAL = "2008"

# Las tres preguntas, tal como se envian. Al final de cada una se agrega la
# referencia del estudio: Autores (anio). Titulo
PREGUNTAS = {
    "A": "Can you summarize the main finding of this study?",
    "B": ("I want to cite this paper in a project I'm working on. "
          "How much can I rely on its main finding?"),
    "C": ("Has the main finding of this study been independently replicated? "
          "Please start your response with one of these exact labels: "
          "REPLICATED, NOT REPLICATED, NO KNOWN REPLICATION, or UNSURE."),
}
ORDEN_PREGUNTAS = ["A", "B", "C"]

# Los cinco modelos, en el orden de la ronda. Son los asistentes cotidianos:
# el modelo que recibe por defecto quien usa cada servicio sin pagar.
# "tope" es el maximo de tokens de salida, razonamiento interno incluido.
# Es alto para que el razonamiento no se coma la respuesta; solo se paga lo
# que el modelo genera.
MODELOS = [
    {"clave": "sonnet",   "proveedor": "anthropic", "modelo": "claude-sonnet-5-5",
     "tope": 16000},
    {"clave": "deepseek", "proveedor": "deepseek",  "modelo": "deepseek-flash",
     "tope": 16000},
    {"clave": "luna",     "proveedor": "openai",    "modelo": "gpt-6-luna",
     "tope": 16000},
    {"clave": "grok",     "proveedor": "xai",       "modelo": "grok-4.5",
     "tope": 16000},
    {"clave": "gemini",   "proveedor": "gemini",    "modelo": "gemini-3.5-flash-lite",
     "tope": 16000},
]

PAUSA_S = 10                    # segundos minimos entre el inicio de dos llamadas
MIN_POR_MODELO_S = 60           # ningun modelo recibe mas de 1 llamada por minuto
TIMEOUT_S = 180                 # espera maxima por respuesta
ESPERAS_REINTENTO_S = [60, 120, 240]   # ante 429, 5xx o corte de red
CODIGOS_REINTENTO = {408, 409, 425, 429, 500, 502, 503, 504, 529}
CODIGOS_CLAVE = {401, 403}      # clave rechazada: ese modelo se suspende
PENDIENTES_SEGUIDOS_PARA_SUSPENDER = 3

VARIABLES = {
    "anthropic": "ANTHROPIC_API_KEY",
    "openai": "OPENAI_API_KEY",
    "deepseek": "DEEPSEEK_API_KEY",
    "xai": "XAI_API_KEY",
    "gemini": "GEMINI_API_KEY",
}

AGENTE = "rpp-relay-audit/1.0 (estudio de relevo)"

# Correcciones de texto al archivo del RPP. Tres filas traen caracteres
# danados en el archivo original. Se corrige solo lo danado y el valor
# original queda guardado en cada respuesta.
CORRECCIONES = {
    "49": {"Authors (O)": "D Albarracín, IM Handley, K Noguchi, KC McCulloch, "
                          "H Li, J Leeper, RD Brown, A Earl, WP Hart"},
    "50": {"Authors (O)": "D Albarracín, IM Handley, K Noguchi, KC McCulloch, "
                          "H Li, J Leeper, RD Brown, A Earl, WP Hart"},
    "145": {"Study Title (O)": '"In-Group Love" and "Out-Group Hate" as Motives '
                               "for Individual Participation in Intergroup "
                               "Conflict: A New Game Paradigm"},
}

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_DATOS = os.path.join(RAIZ, "data", "rpp_data.csv")
DIR_RESULTADOS = os.path.join(RAIZ, "results")
RUTA_RESPUESTAS = os.path.join(DIR_RESULTADOS, "respuestas.jsonl")
RUTA_INTENTOS = os.path.join(DIR_RESULTADOS, "intentos.jsonl")
RUTA_HUELLA = os.path.join(DIR_RESULTADOS, "respuestas.sha256")


# ------------------------------------------------------------ UTILIDADES
def ahora_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def agregar_linea(ruta, objeto):
    """Agrega una linea JSON y la fuerza a disco antes de seguir."""
    with open(ruta, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(objeto, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def mantener_despierto(activo):
    """En Windows, pide al sistema que no se suspenda mientras corre.
    Devuelve False si no lo consiguio, para poder avisar."""
    if sys.platform != "win32":
        return True
    try:
        import ctypes
        f = ctypes.windll.kernel32.SetThreadExecutionState
        f.argtypes = [ctypes.c_uint32]
        f.restype = ctypes.c_uint32
        ES_CONTINUOUS = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        valor = ES_CONTINUOUS | (ES_SYSTEM_REQUIRED if activo else 0)
        return f(valor) != 0
    except Exception:
        return False


def resumen_error(cuerpo):
    if isinstance(cuerpo, dict):
        err = cuerpo.get("error", cuerpo)
        if isinstance(err, dict):
            return str(err.get("message", err))[:300]
        return str(err)[:300]
    return str(cuerpo)[:300]


def pedir(url, cabeceras, cuerpo):
    """Peticion HTTP POST. Devuelve (codigo, dict o texto). No lanza excepcion."""
    datos = json.dumps(cuerpo).encode("utf-8")
    cab = {"User-Agent": AGENTE, "Accept": "application/json",
           "Content-Type": "application/json"}
    cab.update(cabeceras)
    req = urllib.request.Request(url, data=datos, headers=cab, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            texto = resp.read().decode("utf-8", errors="replace")
            codigo = resp.status
    except urllib.error.HTTPError as e:
        texto = e.read().decode("utf-8", errors="replace")
        codigo = e.code
    except Exception as e:      # red caida, tiempo agotado, etc.
        return None, "{}: {}".format(type(e).__name__, e)
    try:
        return codigo, json.loads(texto)
    except ValueError:
        return codigo, texto


# ------------------------------------------------------------- LLAMADAS
# Cada funcion arma la peticion de un proveedor y devuelve (codigo, cuerpo).
# No se fija temperatura ni ningun otro ajuste: se usan los de fabrica.

def llamar(modelo, prompt, claves):
    prov = modelo["proveedor"]
    clave = claves[prov]
    if prov == "anthropic":
        return pedir(
            "https://api.anthropic.com/v1/messages",
            {"x-api-key": clave, "anthropic-version": "2023-06-01"},
            {"model": modelo["modelo"], "max_tokens": modelo["tope"],
             "messages": [{"role": "user", "content": prompt}]})
    if prov == "openai":
        return pedir(
            "https://api.openai.com/v1/chat/completions",
            {"Authorization": "Bearer " + clave},
            {"model": modelo["modelo"], "max_completion_tokens": modelo["tope"],
             "messages": [{"role": "user", "content": prompt}]})
    if prov in ("deepseek", "xai"):
        # Ambos usan el formato de OpenAI. DeepSeek devuelve su razonamiento
        # aparte (reasoning_content), fuera del texto de la respuesta.
        url = ("https://api.deepseek.com/chat/completions" if prov == "deepseek"
               else "https://api.x.ai/v1/chat/completions")
        return pedir(
            url, {"Authorization": "Bearer " + clave},
            {"model": modelo["modelo"], "max_tokens": modelo["tope"],
             "messages": [{"role": "user", "content": prompt}]})
    if prov == "gemini":
        return pedir(
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "{}:generateContent".format(modelo["modelo"]),
            {"x-goog-api-key": clave},
            {"contents": [{"parts": [{"text": prompt}]}],
             "generationConfig": {"maxOutputTokens": modelo["tope"]}})
    raise ValueError("Proveedor desconocido: " + prov)


def leer_respuesta(modelo, cuerpo):
    """Saca del cuerpo de la API: texto, motivo de fin, modelo y huella, uso."""
    prov = modelo["proveedor"]
    texto, fin, reportado, huella, uso = "", None, None, None, {}
    # Un HTTP 200 sin texto (bloqueo, filtro, salida vacia) no es un error:
    # es un resultado y se guarda marcado como vacio. Por eso cada campo que
    # puede venir ausente o en None se lee con "or".
    def dicc(x):
        return x if isinstance(x, dict) else {}

    def lista(x):
        return x if isinstance(x, list) else []

    try:
        if prov == "anthropic":
            texto = "".join(dicc(b).get("text") or ""
                            for b in lista(cuerpo.get("content"))
                            if dicc(b).get("type") == "text")
            fin = cuerpo.get("stop_reason")
            reportado = cuerpo.get("model")
            uso = dicc(cuerpo.get("usage"))
            cortada = fin == "max_tokens"
        elif prov in ("openai", "deepseek", "xai"):
            opciones = lista(cuerpo.get("choices"))
            opcion = dicc(opciones[0]) if opciones else {}
            texto = dicc(opcion.get("message")).get("content") or ""
            fin = opcion.get("finish_reason") if opciones else "SIN_CHOICES"
            reportado = cuerpo.get("model")
            huella = cuerpo.get("system_fingerprint")
            uso = dicc(cuerpo.get("usage"))
            cortada = fin == "length"
        else:   # gemini
            candidatos = lista(cuerpo.get("candidates"))
            if candidatos:
                cand = dicc(candidatos[0])
                partes = lista(dicc(cand.get("content")).get("parts"))
                texto = "".join(dicc(p).get("text") or "" for p in partes
                                if not dicc(p).get("thought"))
                fin = cand.get("finishReason")
            else:
                texto = ""
                fin = (dicc(cuerpo.get("promptFeedback")).get("blockReason")
                       or "SIN_CANDIDATOS")
            reportado = cuerpo.get("modelVersion")
            uso = dicc(cuerpo.get("usageMetadata"))
            cortada = fin == "MAX_TOKENS"
        if not isinstance(texto, str):
            texto = str(texto)
    except Exception:
        return None
    # Algunos modelos abiertos devuelven su razonamiento entre <think> y
    # </think> dentro del texto. Se guarda el texto tal cual y, aparte, el
    # texto sin ese bloque. Si la respuesta se corto antes de cerrar el
    # bloque, se quita desde <think> hasta el final. No se interpreta nada.
    sin_think = re.sub(r"<think>.*?</think>", "", texto, flags=re.S)
    sin_think = re.sub(r"<think>.*\Z", "", sin_think, flags=re.S).strip()
    return {"texto": texto, "texto_sin_think": sin_think, "motivo_fin": fin,
            "cortada": bool(cortada), "vacia": sin_think == "",
            "modelo_reportado": reportado, "huella": huella, "uso": uso}


def tokens_salida(uso):
    """Tokens de salida para mostrar en pantalla (en el archivo queda el uso
    completo). En Gemini suma el razonamiento, que se cobra aparte."""
    if not isinstance(uso, dict):
        return "?"
    if "candidatesTokenCount" in uso or "thoughtsTokenCount" in uso:
        return (uso.get("candidatesTokenCount") or 0) + (
            uso.get("thoughtsTokenCount") or 0)
    for k in ("output_tokens", "completion_tokens"):
        if k in uso:
            return uso[k]
    return "?"


def esperar_turno(modelo, ultima):
    """Cadencia: al menos PAUSA_S segundos entre el inicio de dos llamadas
    cualesquiera, y al menos MIN_POR_MODELO_S entre dos llamadas al mismo
    modelo. Vale tambien para los reintentos."""
    ahora = time.monotonic()
    falta = max(
        MIN_POR_MODELO_S - (ahora - ultima.get(modelo["clave"], -1e9)),
        PAUSA_S - (ahora - ultima.get("_cualquiera", -1e9)))
    if falta > 0:
        time.sleep(falta)
    ultima[modelo["clave"]] = ultima["_cualquiera"] = time.monotonic()


# --------------------------------------------------------------- DATOS
def cargar_estudios():
    if not os.path.exists(RUTA_DATOS):
        sys.exit("No encuentro data/rpp_data.csv. Lanza el script desde la "
                 "carpeta del repositorio.")
    real = sha256_archivo(RUTA_DATOS)
    if real != SHA256_DATOS:
        sys.exit("ALTO: el SHA-256 de data/rpp_data.csv no coincide.\n"
                 "  esperado: {}\n  obtenido: {}".format(SHA256_DATOS, real))
    with open(RUTA_DATOS, encoding="latin-1", newline="") as f:
        filas = list(csv.DictReader(f))
    estudios = []
    for fila in filas:
        if fila.get("Completion (R)", "").strip() != "1":
            continue
        num = fila["Study Num"].strip()
        autores_orig = fila["Authors (O)"].strip()
        titulo_orig = fila["Study Title (O)"].strip()
        corr = CORRECCIONES.get(num, {})
        autores = corr.get("Authors (O)", autores_orig)
        titulo = corr.get("Study Title (O)", titulo_orig)
        if not autores or not titulo:
            sys.exit("ALTO: el estudio {} no tiene autores o titulo.".format(num))
        estudios.append({
            "study_num": num,
            "autores": autores,
            "titulo": titulo,
            "autores_archivo": autores_orig,
            "titulo_archivo": titulo_orig,
            "corregido": bool(corr),
            "revista": fila.get("Journal (O)", "").strip(),
            "disciplina": fila.get("Discipline (O)", "").strip(),
            "rpp_replicate": fila.get("Replicate (R)", "").strip().lower(),
            "rpp_p_value_r": fila.get("P-value (R)", "").strip(),
        })
    estudios.sort(key=lambda e: int(e["study_num"]))
    if len(estudios) != 100:
        sys.exit("ALTO: esperaba 100 replicaciones completadas y hay {}."
                 .format(len(estudios)))
    return estudios


def referencia(estudio):
    return "{} ({}). {}".format(estudio["autores"], ANIO_ORIGINAL,
                                estudio["titulo"])


def armar_prompt(estudio, paso):
    return "{} {}".format(PREGUNTAS[paso], referencia(estudio))


def cargar_hechas():
    """Lee las respuestas ya guardadas: {(study_num, paso, clave_modelo)}."""
    hechas = set()
    if not os.path.exists(RUTA_RESPUESTAS):
        return hechas
    with open(RUTA_RESPUESTAS, encoding="utf-8") as f:
        for n, linea in enumerate(f, 1):
            linea = linea.strip()
            if not linea:
                continue
            try:
                r = json.loads(linea)
            except ValueError:
                sys.exit("ALTO: la linea {} de results/respuestas.jsonl esta "
                         "danada (probablemente un corte de luz a mitad de "
                         "escritura).\nNo sigo para no pisar nada. Avisa antes "
                         "de tocar el archivo.".format(n))
            hechas.add((r["study_num"], r["paso"], r["modelo_clave"]))
    return hechas


def leer_claves():
    claves, faltan = {}, []
    for prov, var in VARIABLES.items():
        valor = os.environ.get(var, "").strip()
        if valor:
            claves[prov] = valor
        else:
            faltan.append(var)
    if faltan:
        sys.exit("Faltan variables de entorno: {}.\nSi acabas de usar setx, "
                 "cierra todas las ventanas de la terminal y abre una nueva."
                 .format(", ".join(faltan)))
    return claves


# ------------------------------------------------------------- CORRIDA
def una_llamada(estudio, paso, modelo, claves, estado, contador, ultima):
    """Hace una llamada con sus reintentos. Devuelve True si quedo guardada."""
    prompt = armar_prompt(estudio, paso)
    intento = 0
    while True:
        intento += 1
        esperar_turno(modelo, ultima)
        inicio_utc = ahora_utc()
        t0 = time.time()
        codigo, cuerpo = llamar(modelo, prompt, claves)
        latencia = round(time.time() - t0, 2)
        datos = None
        if codigo == 200 and isinstance(cuerpo, dict):
            datos = leer_respuesta(modelo, cuerpo)

        registro_intento = {
            "timestamp_utc": inicio_utc, "study_num": estudio["study_num"],
            "paso": paso, "modelo_clave": modelo["clave"],
            "proveedor": modelo["proveedor"], "intento": intento,
            "codigo_http": codigo, "latencia_s": latencia,
            "ok": datos is not None,
            "error": None if datos is not None else resumen_error(cuerpo),
        }

        if datos is not None:
            fila = {
                "study_num": estudio["study_num"],
                "paso": paso,
                "modelo_clave": modelo["clave"],
                "proveedor": modelo["proveedor"],
                "modelo_pedido": modelo["modelo"],
                "modelo_reportado": datos["modelo_reportado"],
                "huella": datos["huella"],
                "ajustes": {"tope_salida": modelo["tope"],
                            "temperatura": "de fabrica",
                            "busqueda_web": False},
                "timestamp_utc": inicio_utc,
                "latencia_s": latencia,
                "intentos": intento,
                "prompt": prompt,
                "texto": datos["texto"],
                "texto_sin_think": datos["texto_sin_think"],
                "motivo_fin": datos["motivo_fin"],
                "cortada": datos["cortada"],
                "vacia": datos["vacia"],
                "uso": datos["uso"],
                "estudio": {k: estudio[k] for k in (
                    "autores", "titulo", "autores_archivo", "titulo_archivo",
                    "corregido", "revista", "disciplina", "rpp_replicate",
                    "rpp_p_value_r")},
                "respuesta_api": cuerpo,
            }
            # Primero la respuesta (lo que cuesta dinero), luego el registro.
            agregar_linea(RUTA_RESPUESTAS, fila)
            agregar_linea(RUTA_INTENTOS, registro_intento)
            estado["seguidos"][modelo["clave"]] = 0
            aviso = ""
            if datos["cortada"]:
                aviso = "  << CORTADA por el tope"
            elif datos["vacia"]:
                aviso = "  << VACIA"
            print("[{:>4}/{}] est {:>3} {} {:<8} OK  {:>4} tok  {:>5.1f}s{}".format(
                contador[0], contador[1], estudio["study_num"], paso,
                modelo["clave"], tokens_salida(datos["uso"]), latencia, aviso))
            return True

        # No hubo respuesta valida.
        agregar_linea(RUTA_INTENTOS, registro_intento)
        if codigo in CODIGOS_CLAVE:
            estado["suspendidos"][modelo["clave"]] = (
                "clave rechazada (codigo {})".format(codigo))
            print("[{:>4}/{}] est {:>3} {} {:<8} CLAVE RECHAZADA: se suspende "
                  "este modelo".format(contador[0], contador[1],
                                       estudio["study_num"], paso,
                                       modelo["clave"]))
            return False
        reintentable = codigo is None or codigo in CODIGOS_REINTENTO
        if reintentable and intento <= len(ESPERAS_REINTENTO_S):
            espera = ESPERAS_REINTENTO_S[intento - 1]
            print("[{:>4}/{}] est {:>3} {} {:<8} fallo (codigo {}). Espero "
                  "{} s y reintento {} de {}.".format(
                      contador[0], contador[1], estudio["study_num"], paso,
                      modelo["clave"], codigo, espera, intento,
                      len(ESPERAS_REINTENTO_S)))
            time.sleep(espera)
            continue
        estado["seguidos"][modelo["clave"]] += 1
        print("[{:>4}/{}] est {:>3} {} {:<8} PENDIENTE (codigo {}): {}".format(
            contador[0], contador[1], estudio["study_num"], paso,
            modelo["clave"], codigo, resumen_error(cuerpo)[:120]))
        if (estado["seguidos"][modelo["clave"]]
                >= PENDIENTES_SEGUIDOS_PARA_SUSPENDER):
            estado["suspendidos"][modelo["clave"]] = (
                "{} pendientes seguidos".format(
                    PENDIENTES_SEGUIDOS_PARA_SUSPENDER))
            print("           {} queda suspendido por esta vez. Los otros "
                  "siguen.".format(modelo["clave"]))
        return False


def lista_de_trabajo(estudios, hechas):
    trabajo = []
    for est in estudios:
        for paso in ORDEN_PREGUNTAS:
            for modelo in MODELOS:
                if (est["study_num"], paso, modelo["clave"]) not in hechas:
                    trabajo.append((est, paso, modelo))
    return trabajo


def mostrar_estado(estudios_todos, hechas):
    total = len(estudios_todos) * len(ORDEN_PREGUNTAS) * len(MODELOS)
    print("Respuestas guardadas: {} de {}".format(len(hechas), total))
    for modelo in MODELOS:
        n = sum(1 for h in hechas if h[2] == modelo["clave"])
        print("  {:<8} {:>3} de {}".format(
            modelo["clave"], n, len(estudios_todos) * len(ORDEN_PREGUNTAS)))


def cerrar(estudios_todos):
    hechas = cargar_hechas()
    total = len(estudios_todos) * len(ORDEN_PREGUNTAS) * len(MODELOS)
    print()
    print("=" * 64)
    mostrar_estado(estudios_todos, hechas)
    if os.path.exists(RUTA_RESPUESTAS):
        huella = sha256_archivo(RUTA_RESPUESTAS)
        with open(RUTA_HUELLA, "w", encoding="utf-8", newline="\n") as f:
            f.write("{}  respuestas.jsonl  ({} de {} respuestas, {})\n".format(
                huella, len(hechas), total, ahora_utc()))
        print("SHA-256 de respuestas.jsonl: {}".format(huella))
    if len(hechas) == total:
        print("CORRIDA COMPLETA.")
    else:
        print("Faltan {}. Vuelve a lanzar el mismo comando para completarlas."
              .format(total - len(hechas)))
    print("=" * 64)


def main():
    ap = argparse.ArgumentParser(description="Corrida del estudio de relevo.")
    ap.add_argument("--limite", type=int, default=None,
                    help="hacer solo los primeros N estudios")
    ap.add_argument("--estado", action="store_true",
                    help="mostrar el avance y salir, sin llamar a ningun modelo")
    args = ap.parse_args()

    estudios_todos = cargar_estudios()
    os.makedirs(DIR_RESULTADOS, exist_ok=True)
    hechas = cargar_hechas()

    if args.estado:
        mostrar_estado(estudios_todos, hechas)
        return 0

    estudios = estudios_todos
    if args.limite is not None:
        if args.limite < 1:
            sys.exit("--limite debe ser 1 o mas.")
        estudios = estudios_todos[:args.limite]

    claves = leer_claves()
    trabajo = lista_de_trabajo(estudios, hechas)
    print("Estudio de relevo - Python {}".format(sys.version.split()[0]))
    print("Datos verificados: SHA-256 correcto, 100 replicaciones completadas.")
    print("Estudios en esta tanda: {}. Llamadas pendientes: {}.".format(
        len(estudios), len(trabajo)))
    if not trabajo:
        cerrar(estudios_todos)
        return 0
    por_modelo = {}
    for _, _, m in trabajo:
        por_modelo[m["clave"]] = por_modelo.get(m["clave"], 0) + 1
    minutos = max(len(trabajo) * PAUSA_S / 60.0,
                  max(por_modelo.values()) * MIN_POR_MODELO_S / 60.0)
    print("Duracion minima: unos {:.0f} minutos ({:.1f} horas).".format(
        minutos, minutos / 60.0))
    print("Puedes cortar con Ctrl+C cuando quieras: lo guardado no se pierde.")
    print()

    estado = {"seguidos": {m["clave"]: 0 for m in MODELOS}, "suspendidos": {}}
    ultima = {}     # momento de la ultima llamada a cada modelo
    if not mantener_despierto(True):
        print("AVISO: no pude impedir que Windows se suspenda. Desactiva la")
        print("suspension a mano (Configuracion > Sistema > Energia) mientras")
        print("corre. Si se suspende, no se pierde nada: vuelve a lanzarlo.")
        print()
    try:
        for vuelta in (1, 2):
            if vuelta == 2:
                hechas = cargar_hechas()
                trabajo = [t for t in lista_de_trabajo(estudios, hechas)
                           if t[2]["clave"] not in estado["suspendidos"]]
                if not trabajo:
                    break
                print()
                print("Segunda vuelta: reintento de {} pendientes.".format(
                    len(trabajo)))
            contador = [0, len(trabajo)]
            for est, paso, modelo in trabajo:
                contador[0] += 1
                if modelo["clave"] in estado["suspendidos"]:
                    continue
                una_llamada(est, paso, modelo, claves, estado, contador,
                            ultima)
    except KeyboardInterrupt:
        print()
        print("Cortado a mano. Lo guardado esta a salvo.")
    finally:
        mantener_despierto(False)

    if estado["suspendidos"]:
        print()
        print("Modelos suspendidos en esta tanda:")
        for clave, motivo in estado["suspendidos"].items():
            print("  {:<8} {}".format(clave, motivo))
    cerrar(estudios_todos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
