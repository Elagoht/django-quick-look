"""
Serializers for recipe API.
"""

from rest_framework import serializers

from core.models import Recipe, Tag, Ingredient


class TagSerializer(serializers.ModelSerializer):
    """Serializer for tags."""

    class Meta:
        model = Tag
        fields = ["id", "name"]
        read_only_fields = ["id"]


class IngredientSerializer(serializers.ModelSerializer):
    """Serializer for ingredients."""

    class Meta:
        model = Ingredient
        fields = ["id", "name"]
        read_only_fields = ["id"]


class RecipeSerializer(serializers.ModelSerializer):
    """Serializer for recipes."""

    tags = TagSerializer(many=True, required=False)
    ingredients = IngredientSerializer(many=True, required=False)

    class Meta:
        model = Recipe
        fields = [
            "id", "title", "time_minutes",
            "price", "link", "image", "tags", "ingredients"
        ]
        read_only_fields = ["id"]

    def _update_tags(self, tags, recipe):
        """Handle updating tags for recipe."""
        auth_user = self.context['request'].user

        tag_objs = [
            Tag.objects.get_or_create(
                user=auth_user,
                **tag,
            )[0]
            for tag in tags
        ]
        recipe.tags.set(tag_objs)

        return recipe

    def _update_ingredients(self, ingredients, recipe):
        """Handle updating ingredients for recipe."""
        auth_user = self.context['request'].user

        ingredient_objs = [
            Ingredient.objects.get_or_create(
                user=auth_user,
                **ingredient,
            )[0]
            for ingredient in ingredients
        ]
        recipe.ingredients.set(ingredient_objs)

        return recipe

    def create(self, validated_data):
        """Create a recipe."""

        tags = validated_data.pop('tags', [])
        ingredients = validated_data.pop('ingredients', [])

        recipe = Recipe.objects.create(**validated_data)

        self._update_tags(tags, recipe)
        self._update_ingredients(ingredients, recipe)

        return recipe

    def update(self, instance, validated_data):
        """Update recipe."""

        tags = validated_data.pop("tags", None)
        if tags is not None:
            self._update_tags(tags, instance)

        ingredients = validated_data.pop('ingredients', None)
        if ingredients is not None:
            self._update_ingredients(ingredients, instance)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance


class RecipeDetailSerializer(RecipeSerializer):
    """Serializer for recipe detail view."""

    class Meta(RecipeSerializer.Meta):
        fields = RecipeSerializer.Meta.fields + ["ingredients", "description"]


class RecipeImageSerializer(serializers.ModelSerializer):
    """Serializer for uploading images to recipes."""

    class Meta:
        model = Recipe
        fields = ["id", "image"]
        read_only_fields = ["id"]
        extra_kwargs = {
            "image": {"required": True}
        }
