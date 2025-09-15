from rest_framework import serializers
from .models import Module, Action, Role, RoleModuleAction

class ModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Module
        fields = "__all__"

class ActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Action
        fields = "__all__"

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ("id","name","description","users")

class RoleModuleActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoleModuleAction
        fields = "__all__"
