"""
Tests for models
"""

from unittest.mock import patch

from decimal import Decimal

from django.test.testcases import TestCase
from django.contrib.auth import get_user_model

from core import models


def create_user(email="user@django.com", password="testpassword"):
    """Create and return a new user."""

    return get_user_model().objects.create_user(email, password)


class ModelTests(TestCase):
    """Test models."""

    def test_create_user_with_email_successfull(self):
        """Test creating a user with an email is successful."""

        email = "test@example.com"
        password = "testpassword"

        user = get_user_model().objects.create_user(
            email=email,
            password=password
        )

        self.assertEqual(user.email, email)
        self.assertTrue(user.check_password(password))

    def test_new_user_email_normalized(self):
        """Test email is normalized for new users."""
        sample_emails = [
            ["test1@email.com", "test1@email.com"],
            ["TEST2@email.com", "test2@email.com"],
            ["Test3@email.CoM", "test3@email.com"],
            ["test4@email.COM", "test4@email.com"],
        ]

        for email, expected in sample_emails:
            user = get_user_model().objects.create_user(
                email, "password"
            )
            self.assertEqual(user.email, expected)

    def test_new_user_without_email(self):
        """Test that creating a user without an email reises a ValueError."""
        with self.assertRaises(ValueError):
            get_user_model().objects.create_user("", "password")

    def test_create_superuser(self):
        """Test creating a superuser."""
        user = get_user_model().objects.create_superuser(
            "root@admin.dev",
            "rootroot"
        )

        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_staff)

    def test_create_recipe(self):
        """Test creating a recipe is successful."""

        user = get_user_model().objects.create_user(
            "test@example.com",
            "testpassword"
        )
        recipe = models.Recipe.objects.create(
            user=user,
            title="Sample recipe",
            time_minutes=5,
            price=Decimal("5.50"),
            description="Sample description."
        )

        self.assertEqual(str(recipe), recipe.title)

    def test_create_tag(self):
        """Test creating a tag is successful."""

        user = create_user()
        tag = models.Tag.objects.create(user=user, name="Tag1")

        self.assertEqual(str(tag), tag.name)

    def test_create_ingredient(self):
        """Test creating an ingredient is successful."""

        user = create_user()
        ingredient = models.Ingredient.objects.create(
            user=user,
            name="Ingredient"
        )

        self.assertEqual(str(ingredient), ingredient.name)

    @patch("core.models.uuid4")
    def test_recipe_file_name_uuid(self, mock_uuid):
        """Test generating image path."""

        uuid = "test-uuid"
        mock_uuid.return_value = uuid
        file_path = models.recipe_image_file_path(None, "example.jpg")

        self.assertEqual(file_path, f"uploads/recipe/{uuid}.jpg")
