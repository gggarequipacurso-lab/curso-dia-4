# Día 4 · Azure OpenAI en la práctica y por qué RAG

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Hoy hacemos las primeras llamadas a un modelo, controlamos sus parámetros, medimos lo que cuestan y preparamos los documentos de la entidad para el RAG de la sesión 5.

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion04.ipynb` | El código de las diapositivas, listo para ejecutar, y los laboratorios con celdas para resolverlos |
| `cuaderno/soluciones_sesion04.ipynb` | El mismo cuaderno con los ejercicios resueltos. Míralo después de intentarlo |
| `practica/lab_s04_llamadas.py` | Para ampliar: el laboratorio 1 en un programa, explicado paso a paso (llamadas, coste, razonamiento y clasificador) |
| `practica/lab_s04_corpus.py` | Para ampliar: el laboratorio 2 en un programa, explicado paso a paso (trocea, vectoriza, guarda y busca) |
| `datos/corpus/` | Cuatro documentos sintéticos: política de créditos, tarifario, preguntas frecuentes y productos de ahorro |
| `.env.example` | Las variables que necesita tu `.env`, sin valores |
| `requirements_ejemplo.txt` | Todas las librerías usadas hasta hoy, con versiones fijadas |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, la que creaste el día 1.

## Antes de empezar (Windows)

**1 · Descarga el material.** En esta página: **Code > Download ZIP**. Descomprímelo dentro de `C:\cursos\curso-agentes`.

**2 · Activa tu entorno** e instala lo nuevo
```
cd C:\cursos\curso-agentes
code .
.venv\Scripts\Activate.ps1
python -m pip install openai==3.3.0 langchain==1.5.2 langchain-core==1.8.4 langchain-openai==1.8.5 langchain-text-splitters==1.2.0
python -m pip freeze > requirements.txt
```

**3 · Completa tu `.env`.** Copia las líneas de `.env.example` al `.env` de `C:\cursos\curso-agentes` y rellénalas con los datos que te da el formador. El `.env` no se sube nunca a Git.

Para comprobarlo, ejecuta la primera celda del cuaderno con el kernel **.venv**: debe decir `Entorno listo`.

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| `KeyError: 'LLM_DEPLOYMENT'` | Falta esa línea en tu `.env`, o el `.env` no está en tu carpeta del curso ni en la de este repositorio |
| Error 401 | La clave no es correcta: revisa que no tenga espacios ni comillas |
| Error 404 | Revisa el nombre del despliegue y que `OPENAI_BASE_URL` termine en `/openai/v1/` |
| Error 429 | La cuota es compartida: espera unos segundos y repite |
| `ModuleNotFoundError` de una librería | Kernel equivocado (*Select Kernel* > **Curso agentes (.venv)**) o instalada sin el `.venv` activado |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |

## Laboratorio 1 (30 min): primeras llamadas con control de parámetros y coste
**Objetivo:** Llamar a tu despliegue, cambiar la pregunta y las instrucciones, y medir el coste

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Una llamada completa (4 min)
2. **Cambia un valor:** Pregunta por una tasa de la Caja (3 min)
3. **Cambia un valor:** Cambia las instrucciones (4 min)
4. **Completa los huecos:** Pon un tope a la respuesta (5 min)
5. **Completa los huecos:** Calcula cuánto ha costado (5 min)
6. **Escríbelo tú:** Escribe tu propia llamada (7 min)
7. **Reto opcional:** Clasifica tres mensajes (10 min)

**Entrega:** Tu cuaderno con los ejercicios y commit local: llamadas con parámetros y coste. Es el entregable del bloque 1.

## Laboratorio 2 (25 min): trocea y vectoriza el corpus de la entidad
**Objetivo:** Dejar listos los 21 trozos de los documentos para el RAG de la sesión 5 y probar una búsqueda

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Corta y etiqueta los cuatro documentos (5 min)
2. **Ejecuta y mira:** Convierte los trozos en vectores y guárdalos (3 min)
3. **Cambia un valor:** Lee otro trozo (3 min)
4. **Completa los huecos:** Quédate solo con el tarifario (4 min)
5. **Completa los huecos:** Los tres trozos más parecidos (4 min)
6. **Escríbelo tú:** Busca con tu propia pregunta (5 min)
7. **Reto opcional:** Trozos grandes (8 min)

**Entrega:** Tu cuaderno con commit local y los archivos trozos_300.json y emb_300.npy, que se crean solos en los ejercicios 1 y 2.

## Para ampliar: los programas completos
No hacen falta para seguir la sesión: son versiones más largas, para quien quiera ver cómo queda todo junto.
Con el `.venv` activado, desde la carpeta de este repositorio:
```
cd practica
python lab_s04_llamadas.py
python lab_s04_corpus.py
```

Todos los datos del curso son sintéticos.
