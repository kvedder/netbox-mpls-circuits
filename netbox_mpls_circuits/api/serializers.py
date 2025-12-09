
from netbox_mpls_circuits.models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNEndpoint, EVPNCircuit, EVPNCircuitEndpoint, EVPNMultihomeEndpoint, EVPNMultihome
from netbox.api.serializers import CustomFieldModelSerializer
from netbox.api.serializers import NetBoxModelSerializer, WritableNestedSerializer
from dcim.api.nested_serializers import NestedInterfaceSerializer, NestedDeviceSerializer


class VPLSServiceTemplateSerializer(NetBoxModelSerializer):
    device = NestedDeviceSerializer(required=False, allow_null=True)
    class Meta:
        model = VPLSServiceTemplate
        fields = '__all__'


class VPLSCircuitEndpointSerializer(NetBoxModelSerializer):
    device = NestedDeviceSerializer(required=False, allow_null=True)
    interface = NestedInterfaceSerializer(required=False, allow_null=True)
    service_template = VPLSServiceTemplateSerializer(required=False, allow_null=True)
    class Meta:
        model = VPLSCircuitEndpoint
        fields = '__all__'


class VPLSCircuitSerializer(NetBoxModelSerializer):
    endpoints = VPLSCircuitEndpointSerializer(many=True, required=False, allow_null=True)
    class Meta:
        model = VPLSCircuit
        fields = '__all__'

class NestedVPLSServiceTemplateSerializer(NetBoxModelSerializer):
    class Meta:
        model = VPLSServiceTemplate
        fields = ('id', "name", "description", "ether_type", "tagging", "action", "vlan_id")

    

class EVPNEndpointSerializer(NetBoxModelSerializer):
    device = NestedDeviceSerializer(required=False, allow_null=True)
    sub_interface = NestedInterfaceSerializer(required=False, allow_null=True)
    class Meta:
        model = EVPNEndpoint
        fields = '__all__'
        
class EVPNCircuitSerializer(NetBoxModelSerializer):
    end_point = EVPNEndpointSerializer(many=True, required=False, allow_null=True)
    class Meta:
        model = EVPNCircuit
        fields = '__all__'



class EVPNCircuitEndpointSerializer(NetBoxModelSerializer):
    end_point = EVPNEndpointSerializer(many=True, source='evpncircuit_set', required=False, allow_null=True)
    circuit = EVPNCircuitSerializer(many=True, source='evpnendpoint_set', required=False, allow_null=True)
    class Meta:
        model = EVPNCircuitEndpoint
        fields = '__all__'



class EVPNMultihomeEndpointSerializer(NetBoxModelSerializer):
    device = NestedDeviceSerializer(required=False, allow_null=True)
    interface = NestedInterfaceSerializer(required=False, allow_null=True)
    class Meta:
        model = EVPNMultihomeEndpoint
        fields = '__all__'

class EVPNMultihomeSerializer(NetBoxModelSerializer):
    end_points = EVPNMultihomeEndpointSerializer(many=True, required=False, allow_null=True)
    class Meta:
        model = EVPNMultihome
        fields ='__all__'