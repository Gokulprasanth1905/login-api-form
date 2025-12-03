from rest_framework import serializers
from .models import User, PlaceDetail

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

class PlaceDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlaceDetail
        fields = "__all__"
        read_only_fields = ("id", "created_at")

    def validate_package_days(self, value):
        if value <= 0:
            raise serializers.ValidationError("Package days must be greater than 0.")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_per_person(self, value):
        if value <= 0:
            raise serializers.ValidationError("Per person must be greater than 0.")
        return value