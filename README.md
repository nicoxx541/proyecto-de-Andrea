# ANDREA 2.0 — asistente personal
Versión de desarrollo. Windows 11 como servidor, iPhone 16 y notebook como clientes. Voz Salomé Neural (es-CO). No es una réplica literal de Jarvis.

## Seguridad y migración ANTES de cambiar de rama
- Revoca la clave publicada anteriormente desde https://platform.openai.com/api-keys y revisa consumo. El historial de Git conserva archivos borrados. Haz el repositorio privado.
- Detén los programas ANDREA y las tareas programadas antiguas. Copia tu andrea.db original, si tiene datos personales, a una carpeta privada fuera de OneDrive. No descargues ni uses la base pública como fuente de datos personales. Conserva el respaldo.
- La nueva versión guarda andrea.db en %LOCALAPPDATA%\ANDREA. Con los procesos detenidos, copia tu respaldo local allí (no sobrescribas una base existente sin respaldo). La migración de columnas es automática.
- Guarda la nueva clave en %LOCALAPPDATA%\ANDREA\.env con OPENAI_API_KEY=... (sin subirla al repositorio). Si usas una clave restringida, habilita Responses. La API requiere facturación.
- Elimina bases y credenciales antiguas de las copias locales sincronizadas y no guardes información personal en el repositorio. La eliminación del historial requiere una operación separada.

## Instalar y ejecutar
Instala Python 3.12 de python.org si no lo tienes. Usa una copia nueva de la rama de desarrollo en una carpeta personal (no OneDrive empresarial). Ejecuta instalar.cmd, después iniciar.cmd. Abre http://127.0.0.1:8765. El token de acceso se genera en %LOCALAPPDATA%\ANDREA\access_token.txt; ábrelo localmente y pégalo en la interfaz. No compartas el token ni lo publiques.
La interfaz permite conversar, consultar el clima y resumen, crear/completar tareas y reproducir voz. Sin clave API puedes usar las funciones no conversacionales. El micrófono del navegador requiere soporte y HTTPS o localhost; el dictado del iPhone también es una alternativa. No existe escucha permanente.

## Pruebas locales
Con el entorno instalado:
    .venv\Scripts\python.exe -m unittest discover -s tests
    .venv\Scripts\python.exe -m compileall -q cerebro.py servidor.py memoria.py servicios.py configuracion.py
Prueba luego el resumen, chat y audio en el navegador. No se ha comprobado hardware real, facturación ni conectividad.

## iPhone y notebook
Instala Tailscale en los equipos personales, inicia sesión en la misma red privada y autoriza solo tus dispositivos. Con ANDREA ejecutándose, configura Tailscale Serve con HTTPS para el puerto local 8765 (consulta https://tailscale.com/docs/features/tailscale-serve). Abre la URL HTTPS privada que te entregue en Safari y añade a pantalla de inicio. NO uses Funnel ni abras puertos públicos. No uses equipos de empresa sin permiso. El PC debe estar encendido.

## Calendario de Apple mediante Atajos (configuración manual)
En iPhone crea un atajo que busque eventos de hoy y los próximos siete días. Construye una lista de diccionarios con titulo e inicio (formato personalizado yyyy-MM-dd HH:mm, zona de Chile). En Obtener contenido de URL, usa POST a la URL privada de ANDREA + /api/agenda, encabezado Authorization: Bearer TU_TOKEN, cuerpo JSON con una clave eventos que contenga la lista. Ejemplo de cuerpo: {"eventos":[{"titulo":"Reunión","inicio":"2026-12-17 09:00"}]}. Cada sincronización reemplaza la agenda importada. Prueba primero manualmente y luego configura una automatización a las 05:55 o al detener la alarma. Concede acceso al calendario. No es sincronización nativa ni bidireccional; solo importa los eventos seleccionados.

## Rutina de las 06:00
Mantén la alarma nativa del iPhone de lunes a viernes. En Windows, configura el Programador de tareas con el intérprete .venv\Scripts\python.exe y la ruta absoluta a resumen_matutino.py, de lunes a viernes a las 06:00, usuario conectado. El servidor no programa una segunda rutina; usa vigilante.py para recordatorios con el mismo intérprete y desactiva instancias antiguas. Evita que el menú antiguo marque tareas como avisadas antes del vigilante. En el iPhone puedes crear un Atajo GET /api/resumen con autorización, extraer texto y usar Leer texto al detener la alarma. Depende de iOS, red y permisos. Para voz colombiana en el navegador usa Escuchar. No es una alarma garantizada cuando el servidor está apagado.

## Televisor Samsung / PC / notebook
Instala y configura Home Assistant en un equipo autorizado, empareja la TV e integra Wake-on-LAN para los PCs compatibles. Crea scripts de Home Assistant con las acciones exactas. En .env privado configura:
    HA_URL=http://IP_PRIVADA_HA:8123
    HA_TOKEN=token_privado
    ANDREA_DISPOSITIVOS='{"Encender TV":"script.encender_tv","Encender PC":"script.encender_pc"}'
Los nombres son ejemplos; no se detectan automáticamente. Se recomienda HTTPS para HA, o una red local confiable. El control requiere confirmación en la interfaz y solo invoca scripts permitidos. La respuesta confirma el envío, no el estado físico. Wake-on-LAN depende de BIOS, tarjeta de red y red local.

## Datos y privacidad
Las consultas de IA y resultados de herramientas necesarios se envían a OpenAI; el texto de voz se envía al servicio de síntesis de Microsoft; Open-Meteo recibe coordenadas configuradas. Usa ANDREA_LAT, ANDREA_LON y ANDREA_CIUDAD para cambiar el clima (Santiago por defecto). ANDREA_MODEL permite cambiar el modelo. No hay ejecución libre de comandos, acceso automático a correos ni cámara, ni app nativa de iOS. El token es de administrador de esta instancia personal: mantenlo privado.
