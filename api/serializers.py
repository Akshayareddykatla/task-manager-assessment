from rest_framework import serializers
from users.models import User
from projects.models import Project
from tasks.models import Task
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'name', 'role']

class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['name', 'email', 'password', 'role']
        
    def create(self, validated_data):
        # We use email as the username since username is required by AbstractUser
        user = User.objects.create_user(
            username=validated_data['email'],
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password'],
            role=validated_data.get('role', 'Member')
        )
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        
        user = authenticate(username=email, password=password)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Invalid credentials")

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ['created_by']

class TaskSerializer(serializers.ModelSerializer):
    # To show names in the response gracefully handling nulls
    project_name = serializers.ReadOnlyField(source='project.name')
    assigned_to_name = serializers.ReadOnlyField(source='assigned_to.name')

    class Meta:
        model = Task
        fields = '__all__'
