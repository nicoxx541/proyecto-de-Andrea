
import asyncio
import os
import edge_tts

VOZ = "es-CO-SalomeNeural"

async def hablar(texto):
    comunicacion = edge_tts.Communicate(
        text=texto,
        voice=VOZ,
        rate="-8%"
    )

    archivo = "andrea.mp3"
    await comunicacion.save(archivo)

    os.startfile(archivo)

async def main():
    mensaje = (
        "Muy buenos días. "
        "Soy Andrea. "
        "¿Cómo amaneciste? "
        "Espero que hayas descansado bien. "
        "Estoy lista para ayudarte a organizar tu día."
    )

    await hablar(mensaje)

asyncio.run(main())
