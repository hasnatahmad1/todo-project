from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import CustomUser, Note


class UserRegistrationSerializer(serializers.ModelSerializer):
    # for confirm password(as known as password2)
    password2 = serializers.CharField(
        write_only=True,
        style={
            'input_type': 'password'
        }
    )

    class Meta:
        model = CustomUser
        fields = ['email', 'password', 'password2']
        extra_kwargs = {
            'password': {
                'write_only': True,
                'style': {'input_type': 'password'}
            }
        }

    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')

        if password != password2:
            raise serializers.ValidationError(
                "Password and Confirm Password are not matched")

        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        validated_data['password'] = make_password(
            validated_data['password'])
        return CustomUser.objects.create(**validated_data)


# ==================================================
# 🔹 JWT Login Serializer (Email + Password)
# ==================================================
class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    # SimpleJWT ko bataya ke username ki jagah email use karni hai
    username_field = 'email'


# ==================================================
# 🔹 User Detail Serializer (/me endpoint)
# ==================================================
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email']


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ['id', 'title', 'description', 'status',
                  'priority', 'created_at', 'updated_at']
