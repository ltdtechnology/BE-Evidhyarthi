from django.contrib import admin
from .models import Organization, OrgUserRole, OrgModule

class OrgUserRoleInline(admin.TabularInline):
    model = OrgUserRole
    extra = 1

class OrgModuleInline(admin.TabularInline):
    model = OrgModule
    extra = 1

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'created_at')
    inlines = [OrgUserRoleInline, OrgModuleInline]

@admin.register(OrgUserRole)
class OrgUserRoleAdmin(admin.ModelAdmin):
    list_display = ('organization', 'user_id', 'role')

@admin.register(OrgModule)
class OrgModuleAdmin(admin.ModelAdmin):
    list_display = ('organization', 'module_key', 'enabled')
