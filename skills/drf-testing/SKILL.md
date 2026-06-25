# Skill: DRF Testing

## When to Load
- Writing API tests
- Setting up test factories
- Mocking external services

## APITestCase Pattern
```python
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse


class UserCreateTests(APITestCase):
    def setUp(self):
        self.url = reverse("user:user-list")
        self.payload = {
            "email": "test@example.com",
            "password": "SecurePass123!",
            "first_name": "Test",
            "last_name": "User",
        }

    def test_create_user_with_valid_data_returns_201(self):
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["email"], self.payload["email"])
        self.assertNotIn("password", response.data)

    def test_create_user_with_duplicate_email_returns_400(self):
        User.objects.create_user(**self.payload)
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_unauthenticated_user_cannot_list(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
```

## Authenticated Test
```python
def test_authenticated_user_can_list(self):
    user = UserFactory()
    self.client.force_authenticate(user=user)
    response = self.client.get(self.url)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
```

## factory_boy
```python
import factory
from factory.django import DjangoModelFactory


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User
        django_get_or_create = ("email",)

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    is_active = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        if not create:
            return
        self.set_password(extracted or "defaultPassword123!")
        self.save()
```

## Checklist
- [ ] `setUp` defines URL and common data
- [ ] One test per scenario
- [ ] Test name describes scenario and expected result
- [ ] Tests are independent (no shared state)
- [ ] External services mocked
- [ ] Permission paths tested (401, 403)
- [ ] Validation paths tested (400)