"""Sesión 4 · Laboratorio 1: llamadas al modelo, parámetros y coste, paso a paso.

Es el laboratorio 1 hecho de principio a fin, para leerlo con calma.
Cada paso imprime un título, así se ve en la terminal qué parte se está ejecutando.

Cómo ejecutarlo (con el .venv activado y tu .env completo):
    python lab_s04_llamadas.py

Qué hace:
  1. Prepara el cliente y lee los precios del .env.
  2. Hace una primera llamada con instrucciones.
  3. Lee lo que hay dentro de la respuesta: estado y tokens.
  4. Calcula cuánto ha costado.
  5. Compara la misma pregunta con poco y con mucho razonamiento.
  6. Clasifica diez mensajes de clientes y cuenta los aciertos.
  7. Pregunta por un dato que el modelo no puede saber.
  8. Suma el gasto de todo el programa.
"""
import os

from dotenv import find_dotenv, load_dotenv
from openai import OpenAI


def titulo(texto):
    """Imprime el título de cada paso, para ver por dónde va el programa."""
    print()
    print("=" * 60)
    print(texto)
    print("=" * 60)


# ----------------------------------------------------------------------
titulo("1. Preparar el cliente y los precios")
# load_dotenv busca el archivo .env subiendo de carpeta en carpeta y lo carga.
load_dotenv(find_dotenv(usecwd=True), override=True)
client = OpenAI()                         # toma la dirección y la clave del .env
MODEL = os.environ["LLM_DEPLOYMENT"]      # el nombre del despliegue de chat

# Del .env todo llega como texto: float lo convierte en número.
precio_entrada = float(os.environ["PRECIO_INPUT_MTOK"])    # USD por millón de tokens
precio_salida = float(os.environ["PRECIO_OUTPUT_MTOK"])
print("Despliegue:", MODEL)
print("Precios por millón de tokens:", precio_entrada, "y", precio_salida, "USD")


def coste_usd(consumo):
    """Lo que costó una llamada, a partir de su usage."""
    entrada = consumo.input_tokens * precio_entrada / 1000000
    salida = consumo.output_tokens * precio_salida / 1000000
    return entrada + salida


gasto_total = 0.0          # aquí sumaremos el coste de todas las llamadas

# ----------------------------------------------------------------------
titulo("2. Primera llamada con instrucciones")
# instructions: cómo debe contestar. input: lo que pregunta la persona.
REGLAS = ("Eres el asistente de atención al cliente de Caja Arequipa. "
          "Responde en español, en un máximo de tres frases. "
          "No inventes tasas ni importes: si no conoces un dato, dilo.")
resp = client.responses.create(
    model=MODEL,
    instructions=REGLAS,
    input="¿Qué necesito para abrir una cuenta de ahorro?",
)
print(resp.output_text)

# ----------------------------------------------------------------------
titulo("3. Qué hay dentro de la respuesta")
print("Estado:", resp.status)                      # completed = terminó bien
print("Tokens enviados:", resp.usage.input_tokens)
print("Tokens recibidos:", resp.usage.output_tokens)
if resp.status != "completed":                     # una respuesta cortada no da error
    print("Ojo, la respuesta se cortó:", resp.incomplete_details)

# ----------------------------------------------------------------------
titulo("4. Cuánto ha costado")
coste = coste_usd(resp.usage)
gasto_total = gasto_total + coste
print(f"Esta llamada: {coste:.6f} USD")
print(f"10,000 llamadas iguales: {coste * 10000:.2f} USD")

# ----------------------------------------------------------------------
titulo("5. Poco o mucho razonamiento")
pregunta = "¿Conviene adelantar cuotas de un crédito personal?"
for esfuerzo in ["low", "high"]:
    r = client.responses.create(
        model=MODEL,
        instructions=REGLAS,
        input=pregunta,
        reasoning={"effort": esfuerzo},    # cuánto piensa antes de contestar
        max_output_tokens=2000,            # tope de salida, con margen para pensar
    )
    pensados = r.usage.output_tokens_details.reasoning_tokens
    coste = coste_usd(r.usage)
    gasto_total = gasto_total + coste
    print(f"Esfuerzo {esfuerzo}: {pensados} tokens pensando, {coste:.6f} USD")
    print("   ", r.output_text)

# ----------------------------------------------------------------------
titulo("6. Clasificar diez mensajes de clientes")
INSTRUCCIONES = """Clasifica el mensaje de un cliente de una caja
de ahorro en UNA categoría: reclamo, consulta_credito,
consulta_ahorro, bloqueo_tarjeta u otro.
Si dudas entre dos, elige la más urgente para el cliente.
Responde solo con la categoría.

Ejemplos:
<mensaje>Me cobraron 2 veces la cuota</mensaje> -> reclamo
<mensaje>Perdí mi tarjeta</mensaje> -> bloqueo_tarjeta"""

# Cada elemento es una pareja: (mensaje, categoría que esperamos).
MENSAJES = [
    ("¿Cuánto pagaría por un préstamo de S/ 8,000?", "consulta_credito"),
    ("Me robaron la tarjeta en el mercado San Camilo", "bloqueo_tarjeta"),
    ("Me descontaron dos veces el ITF este mes", "reclamo"),
    ("¿Qué interés da la cuenta de ahorro a plazo fijo?", "consulta_ahorro"),
    ("Quiero refinanciar mi crédito MYPE", "consulta_credito"),
    ("¿A qué hora abre la agencia de Cayma?", "otro"),
    ("No reconozco un retiro de S/ 300 en el cajero", "reclamo"),
    ("¿Puedo depositar mi CTS en la Caja?", "consulta_ahorro"),
    ("Bloqueen mi tarjeta, la perdí ayer", "bloqueo_tarjeta"),
    ("¿Cuántas cuotas me faltan del préstamo?", "consulta_credito"),
]
aciertos = 0
for mensaje, esperado in MENSAJES:
    r = client.responses.create(
        model=MODEL,
        instructions=INSTRUCCIONES,
        input="<mensaje>" + mensaje + "</mensaje>",   # las marcas separan el mensaje
        reasoning={"effort": "low"},                  # tarea sencilla: poco esfuerzo
    )
    gasto_total = gasto_total + coste_usd(r.usage)
    categoria = r.output_text.strip()                 # strip quita espacios y saltos
    if categoria == esperado:
        aciertos = aciertos + 1
        marca = "bien"
    else:
        marca = "MAL "
    print(f"{marca}  {categoria:18} {mensaje}")
print(f"Aciertos: {aciertos} de {len(MENSAJES)}")

# ----------------------------------------------------------------------
titulo("7. Un dato que el modelo no puede saber")
# El modelo no conoce las tasas de la Caja: esto es lo que resuelve el RAG.
r = client.responses.create(
    model=MODEL,
    instructions=REGLAS,
    input="¿Qué TEA tiene hoy el crédito Construyendo Sueños de Caja Arequipa?",
)
gasto_total = gasto_total + coste_usd(r.usage)
print(r.output_text)

# ----------------------------------------------------------------------
titulo("8. Gasto de todo el programa")
print(f"Total: {gasto_total:.6f} USD")
