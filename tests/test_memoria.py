import tempfile
import unittest
from pathlib import Path
import memoria

class TestMemoria(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.original=memoria.BASE_DATOS
        memoria.BASE_DATOS=Path(self.tmp.name)/"test.db"
        memoria.iniciar_memoria()
    def tearDown(self):
        memoria.BASE_DATOS=self.original
        self.tmp.cleanup()
    def test_tareas(self):
        id=memoria.agregar_tarea("estudiar","2026-12-17 18:00")
        self.assertEqual(memoria.obtener_tareas(),[(id,"estudiar","2026-12-17 18:00")])
        self.assertTrue(memoria.completar_tarea(id))
        self.assertEqual(memoria.obtener_tareas(),[])
    def test_recordatorio(self):
        id=memoria.agregar_tarea("prueba","2026-12-17 06:00")
        self.assertEqual(len(memoria.obtener_recordatorios_pendientes("2026-12-17 06:01")),1)
        memoria.marcar_avisada(id)
        self.assertEqual(memoria.obtener_recordatorios_pendientes("2026-12-17 06:01"),[])
    def test_agenda(self):
        memoria.guardar_agenda([("clase","2026-12-17 09:00")],"2026-12-17")
        self.assertEqual(memoria.agenda()["eventos"],[("clase","2026-12-17 09:00")])
    def test_fecha_invalida(self):
        with self.assertRaises(ValueError): memoria.agregar_tarea("prueba","mañana")
    def test_notas(self):
        memoria.guardar_nota("hola")
        self.assertEqual(memoria.notas()[0][1],"hola")

if __name__=="__main__": unittest.main()
