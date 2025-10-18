import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia
import unicodedata

id1 = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-ES_HELENA_11.0"
id2 = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"
id3 = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0"
id4 = r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_SABINA_11.0"
usuario = "Irving"
webbrowser.register('operagx', None, webbrowser.BackgroundBrowser(r"C:\Users\irvin\AppData\Local\Programs\Opera GX\launcher.exe"))
wikipedia.set_lang("es")

# ------------------ Helpers ------------------

def normalizar(texto:str):
    t = texto.lower()
    t=t.replace("ñ","<enie>").replace("Ñ","<ENIE>")
    t = unicodedata.normalize('NFD',t)
    t = ''.join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = t.replace('<enie>', 'ñ').replace('<ENIE>', 'Ñ')
    t = ' '.join(t.split())
    return t

def abrir_url(url: str):
    try:
        return webbrowser.open(url, new=2)
    except Exception as e:
        print(f"[abrir_url] No pude abrir {url}: {e}")
        return False

def coincide(texto:str, banco: list[str]):
    return any(frase in texto for frase in banco)

def coincide_palabra(texto: str, banco: list[str]):
    acolchonado = f"{texto}"
    return any(f" {p}" in acolchonado for p in banco)

def quitar_disparadores(texto: str, triggers: list[str]) -> str:
    #remueve frases de disparo para extraer la consulta
    t = texto
    for trig in triggers:
        t = t.replace(trig, " ")
    return ' '.join(t.split())

# ------------------ Bancos de frases ------------------
frases_youtube = [
    "abrir youtube", "abre youtube", "abre yt", "abrir yt",
    "abre la pagina de youtube", "abre mi youtube", "quiero ver youtube",
    "pon youtube", "vamos a youtube", "abre videos de youtube", "abre shorts de youtube",
    "yutub", "you tube"
]

frases_navegador = [
    "abrir el navegador", "abre el navegador", "abrir navegador",
    "abre internet", "abre el browser", "abre el explorador",
    "abre la web", "nueva pestana", "abre una pestana",
    "abrir google", "abre google", "vamos a google"
]

frases_fecha = [
    "que dia es hoy", "que dia", "dime la fecha", "fecha de hoy",
    "cual es la fecha", "que fecha es hoy", "hoy que dia es",
    "en que dia estamos", "fecha", "dime el dia"
]

frases_hora_largas = [
    "que hora es", "dime la hora", "me dices la hora", "hora actual",
    "cual es la hora", "me das la hora", "hora por favor", "dame la hora"
]

frases_hora_palabras = ["hora"]

frases_wikipedia = [
    "busca en wikipedia", "buscar en wikipedia", "busca wikipedia",
    "investiga en wikipedia", "consulta en wikipedia", "wikipedia"
]

frases_buscar_web = [
    "busca en internet", "buscar en internet", "busca en la web",
    "buscar en la web", "busca en google", "buscar en google",
    "googlea", "googlealo", "investiga en internet", "investiga en la web"
]

frases_reproducir = [
    "reproducir", "reproduce", "ponme", "pon", "toca",
    "quiero escuchar", "quiero ver", "play"
]

frases_chiste = [
    "broma", "chiste", "cuentame un chiste", "dime un chiste",
    "hazme reir", "cuenta un chiste"
]

frases_acciones = [
    "precio de las acciones", "precio de", "cotizacion de",
    "cuanto vale", "a cuanto esta", "como va"
]

frases_salir = [
    "salir", "termina", "adios", "hasta luego", "chao",
    "cierra", "detente", "para", "stop"
]

cartera = {
    "apple":"AAPL",
    "amazon":"AMZN",
    "google":"GOOGL",
    "alphabet":"GOOGL",
    "microsoft":"MSFT",
    "tesla":"TSLA",
    "meta":"META",
}

# Escuchar microfono y devolver el audio como texto
def transformar_audio_a_texto():
    #Almacenar el recognizer en variable
    r = sr.Recognizer()
    #configurar el microfono
    with sr.Microphone() as origen:
        #tiempo de espera en que se active el microfono
        r.pause_threshold = 0.8

        r.adjust_for_ambient_noise(origen, duration=1)
        
        print("Microfono activo")

        audio = r.listen(origen)

        try:
            pedido = r.recognize_google(audio, language="es-MX")

            print("Dijiste: " + pedido)

            return pedido
        
        except sr.UnknownValueError:

            print("No se entendio")

            return ""
        
        except sr.RequestError as e:
            print(f"No hay servicio: {e}")

            return None
        
        except Exception as e:
            print(f"algo ha salido mal: {e}")

            return None
    
def hablar_asistente(mensaje):
    engine = pyttsx3.init()
    engine.setProperty("voice",id4)

    #Pronuncia mensaje
    engine.say(mensaje)
    engine.runAndWait()

def pedir_fecha():

    dia = datetime.date.today()

    dia_semana = dia.weekday()

    calendario = {0:"Lunes",
                  1:"Martes",
                  2:"Miércoles",
                  3:"Jueves",
                  4:"Viernes",
                  5:"Sábado",
                  6:"Domingo"}
    
    meses = {1:"enero",
            2:"febrero",
            3:"marzo",
            4:"abril",
            5:"mayo",
            6:"junio",
            7:"julio",
            8:"agosto",
            9:"septiembre",
            10:"octubre",
            11:"noviembre",
            12:"diciembre"}

    d = dia.day
    m = dia.month
    y = dia.year

    dia_texto = "primero" if d == 1 else str(d)
    #decir fecha:
    #decir fecha completa
    hablar_asistente(f"Hoy es {calendario[dia_semana]} {dia_texto} de {meses[m]} de {y}")

def pedir_hora():
    ahora = datetime.datetime.now()
    print(ahora)  

    hora_24 = ahora.hour
    minutos = ahora.minute

    hora_12 = hora_24 % 12 or 12

    #Determinar periodo del día
    if hora_24 == 0 and minutos == 0:
        periodo_dia = "de la medianoche"
    elif hora_24 == 12 and minutos == 0:
        periodo_dia = "del mediodia"
    elif 0 <= hora_24 < 6:
        periodo_dia = "de la madrugada"
    elif 6 <= hora_24 < 12:
        periodo_dia = "de la mañana"
    elif 12 <= hora_24 < 20:
        periodo_dia = "de la tarde"
    else:
        periodo_dia = "de la noche"

    horas_palabra = {
        1: "una", 2: "dos", 3: "tres", 4: "cuatro", 5: "cinco", 6: "seis",
        7: "siete", 8: "ocho", 9: "nueve", 10: "diez", 11: "once", 12: "doce"
    }

    hora_12_pal = horas_palabra[hora_12]

    if minutos == 0:
        minutos_frase = "en punto"
    elif minutos == 15:
        minutos_frase = "y cuarto"
    elif minutos == 30:
        minutos_frase = " y media"
    else:
        minutos_frase = f"y {minutos}"

    inicio = "Es la" if hora_12 == 1 else "Son las"

    frase = f"{inicio} {hora_12_pal} {minutos_frase} {periodo_dia}"

    hablar_asistente(frase)

#Funcion saludo inicial
def saludo_inicial():

    hora = datetime.datetime.now()
    if 12 <= hora.hour < 20:
        periodo_dia_saludo = "Buenas tardes"
    elif 6 <= hora.hour < 12:
        periodo_dia_saludo = "Buenos dias"
    else:
        periodo_dia_saludo = "Buenas noches" 

    hablar_asistente(f"Hola {usuario}, {periodo_dia_saludo}. Soy Alí, tu asistente personal. Bienvenido. ¿Cómo puedo ayudarte hoy?")


def pedir_cosas():
    saludo_inicial()

    comenzar = True

    while comenzar:

        pedido = transformar_audio_a_texto()

        if not pedido:
            continue
        
        pedido = normalizar(pedido)

        # --- Abrir YouTube ---
        if coincide(pedido, frases_youtube):
            hablar_asistente("Claro que sí, estoy abriendo Youtube")
            abrir_url("https://www.youtube.com")
            continue
        
        # --- Abrir el navegador (Google) ---
        elif coincide(pedido, frases_navegador):
            hablar_asistente("Con gusto, estoy en eso")
            abrir_url("https://www.google.com")
            continue
        
        # --- Decir la fecha ---
        elif coincide(pedido, frases_fecha):
            pedir_fecha()
            continue

        # --- Decir la hora ---
        elif coincide(pedido,frases_hora_largas) or coincide(pedido,frases_hora_palabras):
            pedir_hora()
            continue

        # --- Buscar en Wikipedia ---
        elif coincide(pedido,frases_wikipedia):
            hablar_asistente("Claro, lo estoy buscando en wikipedia")
            tema = quitar_disparadores(pedido,frases_wikipedia)
            if not tema:
                hablar_asistente("¿Que tema deseas que busque en wikipedia?")
                continue
            try:
                resultado = wikipedia.summary(tema, sentences = 1)
                hablar_asistente("Wikipedia dice lo siguiente")
                hablar_asistente(resultado)
            except wikipedia.DisambiguationError as e:
                opciones = ", ".join(e.options[:3])
                hablar_asistente(f"Hay varias opciones para {tema}. Por ejemplo: {opciones}.")
            except wikipedia.PageError:
                hablar_asistente(f"No encontré una página para {tema} en wikipedia")
            except Exception as e:
                print(f"[Wikipedia] Error: {e}")
                hablar_asistente("Ha ocurrido un problema al consultar en Wikipedia")


        # --- Búsqueda en Internet (Google) ---
        elif coincide(pedido,frases_buscar_web):
            hablar_asistente("Ya mismo, estoy en eso")
            consulta = quitar_disparadores(pedido, frases_buscar_web)
            if not consulta:
                hablar_asistente("¿Qué deseas que busque en internet?")
                continue
            pywhatkit.search(consulta)
            hablar_asistente("Esto es lo que encontré en internet")
            continue

        # --- Reproducir en YouTube ---
        elif coincide(pedido,frases_reproducir):
            hablar_asistente("Excelente, ya mismo lo reproduzco")
            cancion = quitar_disparadores(pedido, frases_reproducir)
            if not cancion:
                hablar_asistente("¿Qué deseas que reproduzca?")
                continue

            pywhatkit.playonyt(pedido)
            continue

        # --- Contar una broma ---
        elif coincide(pedido,frases_chiste):
            hablar_asistente("Por supuesto")
            try:
                chiste = pyjokes.get_joke(language="es")
            except Exception:
                chiste = pyjokes.get_joke()
            
            hablar_asistente(chiste)
            continue

        # --- Precio de las acciones ---
        elif coincide(pedido, frases_acciones):
            hablar_asistente("Déjame revisar el precio")
            nombre = quitar_disparadores(pedido, frases_acciones)
            if not nombre:
                hablar_asistente("¿De qué acción quieres saber el precio?")
                continue

            ticker = cartera.get(nombre, nombre.upper().split()[0])
            try:
                datos = yf.Ticker(ticker).history(period = "1d")
                if datos.empty:
                    hablar_asistente(f"No encontré precio reciente para {nombre}.")
                else:
                    precio = float(datos["Close"].iloc[-1])
                    hablar_asistente(f"El precio de {nombre} es de {precio:.2f} dólares")
                continue
            except Exception as e:
                print(f"[YF] Error: {e}")
                hablar_asistente("Perdón, no pude obtener el precio ahora mismo.")
                continue

        # --- Terminar asistente ---
        elif coincide(pedido,frases_salir):
            hablar_asistente("Hasta luego, fue un gusto ayudarte")
            break

pedir_cosas()

