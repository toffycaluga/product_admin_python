from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from products.models import Product

class Command(BaseCommand):
    help = "Crea grupos, permisos y usuarios de prueba para el admin de productos"

    def handle(self, *args, **options):
        content_type = ContentType.objects.get_for_model(Product)

        perms_needed = {
            "add": Permission.objects.get(codename="add_product", content_type=content_type),
            "change": Permission.objects.get(codename="change_product", content_type=content_type),
            "delete": Permission.objects.get(codename="delete_product", content_type=content_type),
            "view": Permission.objects.get(codename="view_product", content_type=content_type),
        }

        # Grupo: Administradores
        admins_group, _ = Group.objects.get_or_create(name="Administradores")
        admins_group.permissions.set(perms_needed.values())
        admins_group.save()

        # Grupo: Gestores de Productos (sin delete)
        managers_group, _ = Group.objects.get_or_create(name="Gestores de Productos")
        managers_group.permissions.set([perms_needed["add"], perms_needed["change"], perms_needed["view"]])
        managers_group.save()

        # Usuario admin_group (no superuser, pero con grupo administradores)
        if not User.objects.filter(username="admin_group").exists():
            u1 = User.objects.create_user(username="admin_group", password="Admin1234!")
            u1.groups.add(admins_group)
            u1.is_staff = True
            u1.save()

        # Usuario manager_group (gestor sin delete)
        if not User.objects.filter(username="manager_group").exists():
            u2 = User.objects.create_user(username="manager_group", password="Manager1234!")
            u2.groups.add(managers_group)
            u2.is_staff = True
            u2.save()

        # Usuario viewer (sólo ver)
        viewers_group, _ = Group.objects.get_or_create(name="Solo Lectura de Productos")
        viewers_group.permissions.set([perms_needed["view"]])
        viewers_group.save()

        if not User.objects.filter(username="viewer_group").exists():
            u3 = User.objects.create_user(username="viewer_group", password="Viewer1234!")
            u3.groups.add(viewers_group)
            u3.is_staff = True
            u3.save()

        self.stdout.write(self.style.SUCCESS("Seed de grupos/usuarios/permisos aplicado correctamente."))
