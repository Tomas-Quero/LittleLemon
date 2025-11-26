from django.test import TestCase
from django.urls import reverse
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        # Crear datos de prueba
        Menu.objects.create(title="Margherita Pizza", price=12.50, inventory=20)
        Menu.objects.create(title="Spaghetti Carbonara", price=14.00, inventory=15)
        Menu.objects.create(title="Caesar Salad", price=9.99, inventory=10)

    def test_getall(self):
        # Llamar al endpoint
        response = self.client.get(reverse('menu'))  # <- depende de tu URL name

        # Obtener todos los objetos del modelo
        menus = Menu.objects.all()

        # Serializar los objetos
        serializer = MenuSerializer(menus, many=True)

        # Comprobar que la respuesta es igual a lo serializado
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, serializer.data)
