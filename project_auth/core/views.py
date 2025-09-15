from rest_framework import viewsets
from .models import Module, Action, Role, RoleModuleAction 
from .serializers import ModuleSerializer, ActionSerializer, RoleSerializer, RoleModuleActionSerializer
from .permissions import IsDeveloperOrHasModuleAction
from rest_framework.permissions import IsAuthenticated

class ModuleViewSet(viewsets.ModelViewSet):
    queryset = Module.objects.all()
    serializer_class = ModuleSerializer
    permission_classes = [IsAuthenticated, IsDeveloperOrHasModuleAction]

    # Tentukan module_slug untuk permission check; misal slug = 'module'
    # Untuk endpoint ini, action create -> required_action='create'
    def get_permissions(self):
        # set required_action tergantung method
        if self.request.method == "POST":
            self.required_action = "create"
        elif self.request.method in ("PUT","PATCH"):
            self.required_action = "update"
        elif self.request.method == "DELETE":
            self.required_action = "delete"
        else:
            self.required_action = "read"
        self.module_slug = "module"  # developer dapat membuat module 'module' atau gunakan slug dinamis
        return super().get_permissions()

class ActionViewSet(viewsets.ModelViewSet):
    queryset = Action.objects.all()
    serializer_class = ActionSerializer
    permission_classes = [IsAuthenticated]  # hanya developer buat action? bisa tambahkan permission check

class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, IsDeveloperOrHasModuleAction]

class ModuleViewSet(viewsets.ModelViewSet):
    queryset = Module.objects.all()
    serializer_class = ModuleSerializer
    permission_classes = [IsAuthenticated]





class RoleModuleActionViewSet(viewsets.ModelViewSet):
    queryset = RoleModuleAction.objects.all()
    serializer_class = RoleModuleActionSerializer
    permission_classes = [IsAuthenticated]