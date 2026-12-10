from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Municipality


class MunicipalityAdminTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="password",
        )
        self.client.force_login(user)

    def test_changelist_uses_portuguese_field_names(self):
        Municipality.objects.create(
            business_name="Prefeitura",
            email="contato@example.com",
            phone="11999999999",
            cnpj="00.000.000/0001-00",
        )
        response = self.client.get(
            reverse("admin:municipalities_municipality_changelist")
        )

        self.assertEqual(response.status_code, 200)
        for label in ("Nome do município", "Estado", "E-mail", "Telefone", "CNPJ", "Ativo"):
            with self.subTest(label=label):
                self.assertContains(response, label)
