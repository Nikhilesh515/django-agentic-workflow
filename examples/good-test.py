from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.customer.tests.factories import CustomerFactory
from apps.user.tests.factories import UserFactory


class CustomerListTests(APITestCase):
    def setUp(self):
        self.url = reverse("customer:customer-list")
        self.user = UserFactory(is_staff=True)

    def test_staff_user_can_list_customers(self):
        CustomerFactory.create_batch(3)
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 3)

    def test_anonymous_user_cannot_list_customers(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_non_staff_user_gets_403(self):
        regular_user = UserFactory(is_staff=False)
        self.client.force_authenticate(user=regular_user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class CustomerCreateTests(APITestCase):
    def setUp(self):
        self.url = reverse("customer:customer-list")
        self.user = UserFactory(is_staff=True)
        self.client.force_authenticate(user=self.user)
        self.payload = {
            "email": "new@example.com",
            "full_name": "New Customer",
        }

    def test_create_customer_with_valid_data_returns_201(self):
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["email"], self.payload["email"])

    def test_create_customer_with_invalid_email_returns_400(self):
        self.payload["email"] = "not-an-email"
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)