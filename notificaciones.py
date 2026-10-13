
from winotify import Notification, audio


def enviar_notificacion(titulo, mensaje):
    notificacion = Notification(
        app_id="ANDREA",
        title=titulo,
        msg=mensaje,
        duration="long"
    )

    notificacion.set_audio(
        audio.Default,
        loop=False
    )

    notificacion.show()
