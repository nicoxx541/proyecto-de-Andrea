import secrets
import os
import tempfile
from pathlib import Path
from datetime import datetime
from typing import Literal
import edge_tts
from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel, Field
from starlette.background import BackgroundTask
from configuracion import token_acceso
import memoria
import servicios
import cerebro

memoria.iniciar_memoria()
TOKEN=token_acceso()
app=FastAPI(title="ANDREA",docs_url=None,redoc_url=None,openapi_url=None)

def autorizado(authorization: str = Header(default="")):
    if not secrets.compare_digest(authorization, "Bearer "+TOKEN):
        raise HTTPException(401,"Token incorrecto")

class Mensaje(BaseModel):
    role:Literal["user","assistant"]
    content:str=Field(max_length=3000)
class Chat(BaseModel):
    texto:str=Field(min_length=1,max_length=3000)
    historial:list[Mensaje]=Field(default_factory=list,max_length=10)
class Tarea(BaseModel):
    descripcion:str=Field(min_length=1,max_length=500)
    fecha_hora:str|None=None
class Evento(BaseModel):
    titulo:str=Field(min_length=1,max_length=500)
    inicio:str=Field(max_length=32)
class Agenda(BaseModel):
    eventos:list[Evento]=Field(max_length=200)
class Voz(BaseModel):
    texto:str=Field(min_length=1,max_length=3000)
class Control(BaseModel):
    nombre:str=Field(max_length=100)
    confirmado:bool=False

@app.get("/",response_class=HTMLResponse)
def inicio():
    return HTMLResponse(Path(__file__).with_name("interfaz.html").read_text(encoding="utf-8"),headers={"Cache-Control":"no-store","Content-Security-Policy":"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; media-src 'self' blob:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'","X-Content-Type-Options":"nosniff"})

@app.get("/api/tareas",dependencies=[Depends(autorizado)])
def tareas(): return memoria.obtener_tareas()

@app.post("/api/tareas",dependencies=[Depends(autorizado)])
def nueva(t:Tarea):
    try: return {"id":memoria.agregar_tarea(t.descripcion,t.fecha_hora)}
    except ValueError as e: raise HTTPException(400,str(e))

@app.post("/api/tareas/{id}/completar",dependencies=[Depends(autorizado)])
def completar(id:int): return {"completada":memoria.completar_tarea(id)}

@app.get("/api/resumen",dependencies=[Depends(autorizado)])
def resumen(): return {"texto":servicios.resumen()}

@app.post("/api/chat",dependencies=[Depends(autorizado)])
def chat(c:Chat):
    try: return {"texto":cerebro.responder(c.texto,[m.model_dump() for m in c.historial])}
    except Exception: raise HTTPException(502,"No pude consultar la IA; revisa la clave, permisos, modelo y facturación.")

@app.post("/api/agenda",dependencies=[Depends(autorizado)])
def agenda(a:Agenda):
    try:
        eventos=[(e.titulo,datetime.strptime(e.inicio,"%Y-%m-%d %H:%M").strftime("%Y-%m-%d %H:%M")) for e in a.eventos]
        memoria.guardar_agenda(eventos,servicios.ahora().isoformat())
    except ValueError: raise HTTPException(400,"Formato de fecha esperado: YYYY-MM-DD HH:MM")
    return {"importados":len(eventos)}

@app.post("/api/voz",dependencies=[Depends(autorizado)])
async def voz(v:Voz):
    fd,ruta=tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    try:
        await edge_tts.Communicate(v.texto,"es-CO-SalomeNeural",rate="-8%").save(ruta)
        return FileResponse(ruta,media_type="audio/mpeg",background=BackgroundTask(Path(ruta).unlink,missing_ok=True),headers={"Cache-Control":"no-store"})
    except Exception:
        Path(ruta).unlink(missing_ok=True)
        raise HTTPException(502,"No pude generar el audio.")

@app.get("/api/dispositivos",dependencies=[Depends(autorizado)])
def dispositivos(): return list(servicios.dispositivos())

@app.post("/api/control",dependencies=[Depends(autorizado)])
def control(c:Control):
    if not c.confirmado: raise HTTPException(400,"Confirma primero la acción.")
    try: return {"texto":servicios.ejecutar_dispositivo(c.nombre)}
    except Exception: raise HTTPException(502,"No pude enviar la orden. Revisa Home Assistant.")
