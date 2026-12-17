from memoria import iniciar_memoria
from servicios import resumen

def crear_resumen():
    iniciar_memoria()
    return resumen()

def main():
    mensaje=crear_resumen()
    print(mensaje)
    from notificaciones import enviar_notificacion
    enviar_notificacion("ANDREA - Buenos días",mensaje[:500])

if __name__=="__main__":
    main()
