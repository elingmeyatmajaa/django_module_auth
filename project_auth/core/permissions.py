from rest_framework.permissions import BasePermission
from core.models import Module, Action, RoleModuleAction

class IsDeveloperOrHasModuleAction(BasePermission):
    """
    Izinkan kalau user.is_developer True,
    atau user punya role yang memberi action tertentu pada module slug.
    View harus set `required_action` and `module_slug` attributes.
    """
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if getattr(user, "is_developer", False):
            return True
        required_action = getattr(view, "required_action", None)
        module_slug = getattr(view, "module_slug", None)
        if not required_action or not module_slug:
            # fallback: jika view tidak menentukan, pakai default authenticated
            return True
        try:
            module = Module.objects.get(slug=module_slug)
            action = Action.objects.get(code=required_action)
        except (Module.DoesNotExist, Action.DoesNotExist):
            return False
        # cek apakah ada RoleModuleAction untuk salah satu role user
        roles = user.roles.all()
        return RoleModuleAction.objects.filter(role__in=roles, module=module, action=action).exists()
