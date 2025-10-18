# Asistente de Voz - Alí

**Autor:** Irving Rodríguez Rodríguez  
**Lenguaje:** Python 3.10+  
**Estado:** Proyecto funcional  
**Nombre del asistente:** Alí  

---

## Descripción general

Este proyecto implementa un asistente de voz en Python, capaz de escuchar, responder y ejecutar acciones comunes mediante comandos hablados.  
El asistente utiliza diversas librerías para interactuar con el usuario, obtener información de Internet, contar chistes, reproducir música y consultar precios de acciones.

---

## Funcionalidades principales

| Categoría | Comando ejemplo | Acción realizada |
|------------|-----------------|------------------|
| YouTube | "Abre YouTube", "Pon música de Linkin Park" | Abre YouTube o reproduce un video específico |
| Navegador | "Abre Google", "Navegador" | Abre el navegador web configurado (Opera GX) |
| Fecha | "¿Qué día es hoy?" | Muestra y dice la fecha actual |
| Hora | "¿Qué hora es?" | Indica la hora en formato natural |
| Wikipedia | "Busca en Wikipedia Albert Einstein" | Lee un resumen del tema consultado |
| Búsqueda web | "Busca en Internet inteligencia artificial" | Realiza una búsqueda en Google |
| Finanzas | "Precio de las acciones de Tesla" | Consulta el precio actual de una acción con Yahoo Finance |
| Entretenimiento | "Cuéntame un chiste" | Dice un chiste aleatorio con pyjokes |
| Salir | "Adiós", "Cierra", "Detente" | Finaliza la sesión del asistente |

---

## Librerías utilizadas

- pyttsx3 – Síntesis de voz (voz natural en español)  
- speech_recognition – Reconocimiento de voz con Google Speech API  
- pywhatkit – Reproducción en YouTube y búsquedas web  
- yfinance – Consulta de datos financieros y cotizaciones  
- pyjokes – Chistes aleatorios  
- wikipedia – Búsquedas enciclopédicas  
- unicodedata, datetime, webbrowser – Utilidades del sistema

---

## Instalación

1. Instala las dependencias necesarias:
   ```bash
   pip install pyttsx3 SpeechRecognition pywhatkit yfinance pyjokes wikipedia
   ```

2. Asegúrate de tener un micrófono conectado y configurado correctamente.

3. Ejecuta el asistente:
   ```bash
   python asistente_voz.py
   ```

4. Prueba con algunos comandos:
   ```
   abre youtube
   dime la hora
   cuéntame un chiste
   busca en wikipedia python
   ```

---

## Estructura del código

```
asistente_voz.py
├── normalizar()                 → Limpia y estandariza texto
├── abrir_url()                  → Abre una URL en Opera GX
├── transformar_audio_a_texto()  → Convierte voz a texto
├── hablar_asistente()           → Reproduce voz sintética
├── pedir_fecha(), pedir_hora()  → Indican fecha y hora actuales
├── pedir_cosas()                → Bucle principal del asistente
└── Bancos de frases             → Listas de activadores por categoría
```

---

## Ejemplo de ejecución

```
Microfono activo
Dijiste: abre youtube
Asistente: Claro que sí, estoy abriendo YouTube.
```

---

## Próximas mejoras

- Implementar detección contextual de intenciones con NLP (SpaCy o Transformers).  
- Añadir integración con APIs de clima, recordatorios y alarmas.  
- Crear una interfaz gráfica (GUI) con Tkinter o PyQt.  
- Incorporar modo offline completo con modelos locales.

---

## Créditos

Proyecto desarrollado por Irving Rodríguez Rodríguez como práctica de integración de librerías de Python aplicadas a inteligencia artificial, automatización y asistentes personales.
