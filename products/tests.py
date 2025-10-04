from django.test import TestCase
from django.contrib.auth.models import User, Group, Permission
from django.urls import reverse
from .models import Product

class AdminPermissionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # crear producto de ejemplo
        cls.product = Product.objects.create(
            name="Producto Prueba",
            description="Desc",
            price=1000,
            stock=10,
        )

        # grupos y permisos
        from django.contrib.contenttypes.models import ContentType
        ct = ContentType.objects.get_for_model(Product)
        add_p = Permission.objects.get(codename="add_product", content_type=ct)
        change_p = Permission.objects.get(codename="change_product", content_type=ct)
        delete_p = Permission.objects.get(codename="delete_product", content_type=ct)
        view_p = Permission.objects.get(codename="view_product", content_type=ct)

        admins, _ = Group.objects.get_or_create(name="Administradores")
        admins.permissions.set([add_p, change_p, delete_p, view_p])

        managers, _ = Group.objects.get_or_create(name="Gestores de Productos")
        managers.permissions.set([add_p, change_p, view_p])

        viewers, _ = Group.objects.get_or_create(name="Solo Lectura de Productos")
        viewers.permissions.set([view_p])

        # usuarios
        cls.u_admin = User.objects.create_user("admin_group", password="Admin1234!", is_staff=True)
        cls.u_admin.groups.add(admins)

        cls.u_manager = User.objects.create_user("manager_group", password="Manager1234!", is_staff=True)
        cls.u_manager.groups.add(managers)

        cls.u_viewer = User.objects.create_user("viewer_group", password="Viewer1234!", is_staff=True)
        cls.u_viewer.groups.add(viewers)

    def test_admin_can_delete(self):
        self.client.login(username="admin_group", password="Admin1234!")
        url = reverse("admin:products_product_delete", args=[self.product.id])
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)  # puede ver la página de confirmación

    def test_manager_cannot_delete(self):
        self.client.login(username="manager_group", password="Manager1234!")
        url = reverse("admin:products_product_delete", args=[self.product.id])
        resp = self.client.get(url)
        # sin permiso => 403 Forbidden
        self.assertIn(resp.status_code, (302, 403))  # Django puede redirigir hacia login o devolver 403
        # adicionalmente, intenta la acción POST (borrado) y espera bloqueo
        post = self.client.post(url, {"post": "yes"})
        self.assertIn(post.status_code, (302, 403))

    def test_viewer_only_view(self):
        self.client.login(username="viewer_group", password="Viewer1234!")
        changelist = reverse("admin:products_product_changelist")
        resp = self.client.get(changelist)
        self.assertEqual(resp.status_code, 200)  # puede ver listado

        add_url = reverse("admin:products_product_add")
        resp2 = self.client.get(add_url)
        self.assertIn(resp2.status_code, (302, 403))  # no debería poder agregar
