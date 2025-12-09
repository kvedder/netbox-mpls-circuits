from rest_framework.viewsets import ModelViewSet
from netbox_mpls_circuits.models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNEndpoint, EVPNCircuit, EVPNCircuitEndpoint, EVPNMultihomeEndpoint, EVPNMultihome
from .serializers import VPLSCircuitSerializer, VPLSServiceTemplateSerializer, VPLSCircuitEndpointSerializer, EVPNEndpointSerializer, EVPNCircuitSerializer, EVPNCircuitEndpointSerializer, EVPNMultihomeEndpointSerializer, EVPNMultihomeSerializer
from netbox_mpls_circuits.filters import VPLSServiceTemplateFilterSet, VPLSCircuitFilterSet, VPLSCircuitEndpointFilterSet, EVPNEndpointFilterSet, EVPNCircuitFilterSet, EVPNCircuitEndpointFilterSet, EVPNMultihomeEndpointFilterSet, EVPNMultihomeFilterSet



class VPLSCircuitViewSet(ModelViewSet):
    queryset = VPLSCircuit.objects.all()
    serializer_class = VPLSCircuitSerializer
    filterset_class = VPLSCircuitFilterSet


class VPLSCircuitEndpointViewSet(ModelViewSet):
    queryset = VPLSCircuitEndpoint.objects.all()
    serializer_class = VPLSCircuitEndpointSerializer
    filterset_class = VPLSCircuitEndpointFilterSet


class VPLSServiceTemplateViewSet(ModelViewSet):
    # def get_queryset(self):
    #     try:
    #         return ServiceTemplate.objects.filter(**request.GET)
    #     except FieldError:
    #         return ServiceTemplate.objects.none()
    queryset = VPLSServiceTemplate.objects.all()
    serializer_class = VPLSServiceTemplateSerializer
    filterset_class = VPLSServiceTemplateFilterSet


class EVPNEndpointViewSet(ModelViewSet):
    queryset = EVPNEndpoint.objects.all()
    serializer_class = EVPNEndpointSerializer
    filterset_class = EVPNEndpointFilterSet

class EVPNCircuitViewSet(ModelViewSet):
    queryset = EVPNCircuit.objects.all()
    serializer_class = EVPNCircuitSerializer
    filterset_class = EVPNCircuitFilterSet

class EVPNCircuitEndpointViewSet(ModelViewSet):
    queryset = EVPNCircuitEndpoint.objects.all()
    serializer_class = EVPNCircuitEndpointSerializer
    filterset_class = EVPNCircuitEndpointFilterSet

class EVPNMultihomeEndpointViewSet(ModelViewSet):
    queryset = EVPNMultihomeEndpoint.objects.all()
    serializer_class = EVPNMultihomeEndpointSerializer
    filterset_class = EVPNMultihomeEndpointFilterSet

class EVPNMultihomeViewSet(ModelViewSet):
    queryset = EVPNMultihome.objects.all()
    serializer_class = EVPNMultihomeSerializer
    filterset_class = EVPNMultihomeFilterSet