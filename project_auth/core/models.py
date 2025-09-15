from django.db import models
from django.conf import settings

class Module(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Action(models.Model):
    # actions like CREATE, READ, UPDATE, DELETE (anda bisa tambah)
    code = models.CharField(max_length=32, unique=True)  # e.g. 'create', 'read'
    label = models.CharField(max_length=64)

    def __str__(self):
        return self.code

class Role(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="roles", blank=True)

    def __str__(self):
        return self.name

class RoleModuleAction(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_module_actions")
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    action = models.ForeignKey(Action, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("role", "module", "action")
