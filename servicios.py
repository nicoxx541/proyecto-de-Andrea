import os
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from configuracion import PRIVADO
import memoria

ZONA = ZoneInfo("America/Santiago")

def ahora():
    return datetime.now(ZONA)

def clima():
    parametros = urlencode({"latitude":os.getenv("ANDREA_LAT","-33.45"),"longitude":os.getenv("ANDREA_LON","-70.66"),"current":"temperature_2m,weather_code","daily":"temperature_2m_max,temperature_2m_min,precipitation_probability_max","timezone":"America/Santiago","forecast_days":1})
    with urlopen("https://api.open-meteo.com/v1/forecast?"+parametros,timeout=8) as r:
        datos=json.load(r)
    c,d=datos["current"],datos["daily"]
    return {"lugar":os.getenv("ANDREA_CIUDAD","Santiago"),"temperatura":c["temperature_2m"],"codigo":c["weather_code"],"minima":d["temperature_2m_min"][0],"maxima":d["temperature_2m_max"][0],"probabilidad_lluvia":d["precipitation_probability_max"][0]}

def resumen():
    t=ahora()
    hoy=t.strftime("%Y-%m-%d")
    pendientes=memoria.obtener_tareas()
    lineas=[f"¡Muy buenos días! Son las {t:%H:%M} del {t:%d/%m/%Y}."]
    try:
        w=clima()
        lineas.append(f"En {w['lugar']} hay {w['temperatura']} grados. Mínima {w['minima']}, máxima {w['maxima']}. Probabilidad de precipitación: {w['probabilidad_lluvia']} por ciento.")
    except Exception:
        lineas.append("No pude consultar el clima en este momento.")
    a=memoria.agenda()
    if a["sincronizado"] and a["sincronizado"].startswith(hoy):
        eventos=[f"{inicio[11:16]}: {titulo}" for titulo,inicio in a["eventos"] if inicio.startswith(hoy)]
        lineas.append("Calendario de hoy: "+("; ".join(eventos) or "sin eventos en la última sincronización."))
    else:
        lineas.append("Tu calendario de Apple todavía no se ha sincronizado hoy.")
    tareas=[f"{f[11:16]}: {d}" for _,d,f in pendientes if f and f.startswith(hoy)]
    atrasadas=[d for _,d,f in pendientes if f and f[:10]<hoy]
    sin_fecha=[d for _,d,f in pendientes if not f]
    lineas.append("Tareas de hoy: "+("; ".join(tareas) or "ninguna con fecha de hoy."))
    if atrasadas: lineas.append("Atrasadas: "+"; ".join(atrasadas))
    if sin_fecha: lineas.append("Sin fecha: "+"; ".join(sin_fecha))
    return "\n".join(lineas)

def dispositivos():
    # Configurar únicamente scripts propios de Home Assistant, no comandos libres.
    config=json.loads(os.getenv("ANDREA_DISPOSITIVOS","{}"))
    if not isinstance(config,dict): raise ValueError("Configuración inválida")
    return {k:v for k,v in config.items() if isinstance(v,str) and v.startswith("script.") and v.replace("_","").replace(".","").isalnum()}

def ejecutar_dispositivo(nombre):
    script=dispositivos().get(nombre)
    url=os.getenv("HA_URL","").rstrip("/")
    token=os.getenv("HA_TOKEN","")
    if not script or not url or not token:
        raise ValueError("Dispositivo no configurado.")
    if not url.startswith(("http://","https://")):
        raise ValueError("URL de Home Assistant inválida.")
    req=Request(url+"/api/services/script/turn_on",data=json.dumps({"entity_id":script}).encode(),headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"},method="POST")
    with urlopen(req,timeout=10) as r:
        if not 200<=r.status<300: raise RuntimeError("Home Assistant rechazó la acción.")
    return "Orden enviada a Home Assistant; el estado físico aún no está verificado."
