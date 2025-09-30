import json
from rest_framework import serializers
from .models import Organization, OrgUserRole, OrgModule

class OrgUserRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrgUserRole
        fields = ['user_id', 'role']

class OrgModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrgModule
        fields = ['module_key', 'enabled']

class OrganizationCreateSerializer(serializers.ModelSerializer):
    users = serializers.CharField(write_only=True)      # Accept JSON string
    modules = serializers.CharField(write_only=True)    # Accept JSON string
    email = serializers.EmailField(required=False)
    phone = serializers.CharField(required=False)
    logo = serializers.ImageField(required=False)

    class Meta:
        model = Organization
        fields = ['id', 'name', 'email', 'phone', 'logo', 'users', 'modules']

    def create(self, validated_data):
        users_data = json.loads(validated_data.pop('users', '[]'))
        modules_data = json.loads(validated_data.pop('modules', '[]'))
        org = Organization.objects.create(**validated_data)
        for user in users_data:
            OrgUserRole.objects.create(organization=org, **user)
        for module_key in modules_data:
            OrgModule.objects.create(organization=org, module_key=module_key, enabled=True)
        return org

class OrganizationRetrieveSerializer(serializers.ModelSerializer):
    users = serializers.SerializerMethodField()
    modules = serializers.SerializerMethodField()
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = Organization
        fields = ['id', 'name', 'email', 'phone', 'logo_url', 'created_at', 'users', 'modules']

    def get_users(self, obj):
        return OrgUserRoleSerializer(obj.orguserrole_set.all(), many=True).data

    def get_modules(self, obj):
        return OrgModuleSerializer(obj.orgmodule_set.all(), many=True).data

    def get_logo_url(self, obj):
        request = self.context.get('request')
        if obj.logo and hasattr(obj.logo, 'url'):
            if request:
                return request.build_absolute_uri(obj.logo.url)
            return obj.logo.url
        return None
