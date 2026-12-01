from rest_framework import serializers
from .models import WarehouseUser

class CreateUserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=12,
        max_length=128
    )

    class Meta:
        model = WarehouseUser
        fields = ["username", "email", "password", "role"]

    def create(self, validated_data):
        password = validated_data.pop("password")

        user = WarehouseUser(**validated_data)
        user.set_password(password)
        user.save()

        return user

    def validate_role(self, value):
        if value not in [
            WarehouseUser.Role.AUDITOR,
            WarehouseUser.Role.TECHNICIAN
        ]:
            raise serializers.ValidationError(
                "Only Auditor and Technician roles can be assigned."
            )

        return value

class UserListSerializer(serializers.ModelSerializer):

    class Meta:
        model = WarehouseUser
        fields = [
            "id",
            "username",
            "email",
            "role",
            "is_active",
            "date_joined"
        ]
        
class UpdateUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = WarehouseUser
        fields = ["username", "email", "role"]

    def validate_role(self, value):
        if value not in [
            WarehouseUser.Role.AUDITOR,
            WarehouseUser.Role.TECHNICIAN
        ]:
            raise serializers.ValidationError(
                "Only Auditor and Technician roles can be assigned."
            )

        return value
    
class ResetPasswordSerializer(serializers.Serializer):

    password = serializers.CharField(
        write_only=True,
        min_length=12,
        max_length=128
    )
