from django.test import TestCase
from django.db.utils import IntegrityError
from django.core.exceptions import ValidationError
from inventario.models import Inventario
from libros.models import Libros
from programas.models import Programa


class TestInventarioModel(TestCase):
    def setUp(self):
        # Configuración de datos de prueba
        # Creacion de programa y libros
        self.programa = Programa.objects.create(
            clave_programa="PRG001",
            nombre_programa="Programa de Educación Básica",
            descripcion="Descripción del programa",
            estatus_programa="activo"
        )

        self.libro1 = Libros.objects.create(
            claveLibro="ABC123",
            tituloLibro="Mi Primer Libro",
            programalibro=self.programa,  
            nivelLibro=Libros.PREESCOLAR,
            gradoLibro=Libros.PRIMERO,
            unidadesCajaLibro=24,
            dirigido=Libros.ALUMNO
        )

        self.libro2 = Libros.objects.create(
            claveLibro="ABC1234",
            tituloLibro="Mi Segundo Libro",
            programalibro=self.programa,
            nivelLibro=Libros.SECUNDARIA,
            gradoLibro=Libros.SEGUNDO,
            unidadesCajaLibro=30,
            dirigido=Libros.MAESTRO
        )

        self.libro3 = Libros.objects.create(
            claveLibro="ABC12345",
            tituloLibro="Mi Tercer Libro",
            programalibro=self.programa,
            nivelLibro=Libros.TELESECUNDARIA,
            gradoLibro=Libros.TERCERO,
            unidadesCajaLibro=15,
            dirigido=Libros.ALUMNO
        )

        self.libro4 = Libros.objects.create(
            claveLibro="ABC123456",
            tituloLibro="Mi Cuarto Libro",
            programalibro=self.programa,
            nivelLibro=Libros.BACHILLERATO,
            gradoLibro=Libros.TODOS,
            unidadesCajaLibro=10,
            dirigido=Libros.MAESTRO
        )

    def test_inventario_str(self):
        """
        Prueba que el método __str__ del modelo Inventario devuelva el formato correcto.
        """
        inventarioStr = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        # Representación esperada
        expected_str = "Mi Primer Libro - 10 unidades"
        # Comparar la salida de __str__ con el valor esperado
        self.assertEqual(str(inventarioStr), expected_str)

    def test_inventario_vacio(self):
        """Verifica que al inicio no existan registros en el inventario."""
        self.assertEqual(Inventario.objects.count(), 0)

    def test_agregar_libro_valido_al_inventario(self):
        """Prueba agregar un libro válido al inventario."""
        Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        self.assertEqual(Inventario.objects.count(), 1)

    def test_verificar_datos_libro_con_inventario(self):
        """Verifica que el libro asociado en el inventario coincide con el esperado."""
        inventario = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        self.assertEqual(inventario.libro, self.libro1)

    def test_cantidad_libro_es_10_en_inventario(self):
        """Verifica que la cantidad de libros en el inventario sea la indicada."""
        inventario = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        self.assertEqual(inventario.cantidad, 10)

    def test_claveCt_libro_es_CT12345_en_inventario(self):
        """Verifica que la clave CT asociada sea la correcta."""
        inventario = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        # Verifica que la clabeCt es la correcta
        self.assertEqual(inventario.claveCt, "CT12345")

    def test_libro_es_requerido_en_agregar_inventario(self):
        """Prueba que la creación de inventario falle si falta el campo 'libro'."""
        with self.assertRaises(IntegrityError):
            Inventario.objects.create(
                fechaIngreso="2024-11-07 10:00:00",
                cantidad=10,
                claveCt="CT12345"
            )

    def test_fechaIngreso_libro_es_requerido_en_inventario(self):
        """Prueba que la creación de inventario falle si falta el campo 'fechaIngreso'."""
        # Intenta crear un objeto Inventario sin especificar una fecha de ingreso
        with self.assertRaises(IntegrityError):
            Inventario.objects.create(
                libro=self.libro2,
                cantidad=10,
                claveCt="CT12345"
            )

    def test_cantidad_libro_es_requerido_en_inventario(self):
        """Prueba que la creación de inventario falle si falta el campo 'cantidad'."""
        with self.assertRaises(IntegrityError):
            Inventario.objects.create(
                libro=self.libro3,
                fechaIngreso="2024-11-07 10:00:00",
                claveCt="CT12345"
            )

    def test_claveCt_libro_es_requerido_en_inventario(self):
        """Prueba que 'claveCt' sea obligatorio en el inventario."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10
        )
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_todos_los_campos_son_requeridos_inventario(self):
        """Prueba que todos los campos sean obligatorios al crear un inventario vacío."""
        with self.assertRaises(IntegrityError):
            Inventario.objects.create()

    def test_cantidad_no_puede_ser_negativa(self):
        """Prueba que la cantidad no pueda ser negativa."""
        with self.assertRaises(ValidationError):
            inventario = Inventario(
                libro=self.libro1,
                fechaIngreso="2024-11-07 10:00:00",
                cantidad=-1,
                claveCt="CT12345")
            inventario.full_clean()

    def test_cantidad_puede_ser_cero(self):
        """Prueba que sea posible agregar un inventario con cantidad 0."""
        inventario = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=0,
            claveCt="CT12345")
        self.assertEqual(inventario.cantidad, 0)

    def test_claveCt_maxima_longitud(self):
        """Prueba que 'claveCt' no exceda la longitud máxima permitida."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=5, claveCt="A" * 11)
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_fechaIngreso_mes_invalido_agregar_inventario(self):
        """Prueba que no se puedan ingresar fechas inválidas en 'fechaIngreso'."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-13-07",
            cantidad=5, claveCt="A")
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_fechaIngreso_dia_invalid0_agregar_inventario(self):
        """Prueba que no se puedan ingresar fechas inválidas en 'fechaIngreso'."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-12-34",
            cantidad=5, claveCt="A")
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_fechaIngreso_hora_invalida_agregar_inventario(self):
        """Prueba que no se puedan ingresar fechas inválidas en 'fechaIngreso'."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-11-07 25:00:00",
            cantidad=5, claveCt="A")
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_fechaIngreso_minutos_invalidos_agregar_inventario(self):
        """Prueba que no se puedan ingresar fechas inválidas en 'fechaIngreso'."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-11-07 00:61:00",
            cantidad=5, claveCt="A")
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    def test_fechaIngreso_segundos_invalidos_agregar_inventario(self):
        """Prueba que no se puedan ingresar fechas inválidas en 'fechaIngreso'."""
        inventario = Inventario(
            libro=self.libro1,
            fechaIngreso="2024-11-07 00:00:61",
            cantidad=5, claveCt="A")
        with self.assertRaises(ValidationError):
            inventario.full_clean()

    # Aceptar fechas reales futuras?
    # def test_fechaIngreso3_fecha_invalida_agregar_inventario(self):
    #     # Dispara la validación del campo fechaIngreso
    #     inventario = Inventario(
    #         libro=self.libro1,
    #         fechaIngreso="2025-12-28",
    #         cantidad=5, claveCt="A")
    #     with self.assertRaises(ValidationError):
    #         inventario.full_clean()

    def test_3_libros_en_inventario(self):
        """Verifica que se puedan crear múltiples registros en el inventario."""
        Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        Inventario.objects.create(
            libro=self.libro2,
            fechaIngreso="2024-11-07 10:00:02",
            cantidad=10,
            claveCt="CT123455"
        )
        Inventario.objects.create(
            libro=self.libro3,
            fechaIngreso="2024-11-07 10:00:05",
            cantidad=10,
            claveCt="CT1234566"
        )
        self.assertEqual(Inventario.objects.count(), 3)

    def test_libro1_es_igual_en_inventario(self):
        """Verifica que se pueda obtener un inventario con un libro específico."""
        inventario1 = Inventario.objects.create(
            libro=self.libro1,
            fechaIngreso="2024-11-07 10:00:00",
            cantidad=10,
            claveCt="CT12345"
        )
        Inventario.objects.create(
            libro=self.libro2,
            fechaIngreso="2024-11-07 10:00:02",
            cantidad=10,
            claveCt="CT123455"
        )
        Inventario.objects.create(
            libro=self.libro3,
            fechaIngreso="2024-11-07 10:00:05",
            cantidad=10,
            claveCt="CT1234566"
        )
        Inventario.objects.create(
            libro=self.libro4,
            fechaIngreso="2024-11-07 10:01:05",
            cantidad=10,
            claveCt="CT1234567"
        )
        self.assertEqual(inventario1.libro, self.libro1)
