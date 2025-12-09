import django_filters
from django.db.models import Q
from .models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNEndpoint, EVPNCircuit, EVPNCircuitEndpoint, EVPNMultihomeEndpoint, EVPNMultihome
from extras.filters import TagFilter
from dcim.models import Interface, Device
from ipam.models import VLAN


class VPLSCircuitFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )

    tag = TagFilter()

    class Meta:
        model = VPLSCircuit
        # fields = ["name", "description", "id_number", "signaling_type", "status"]
        fields = ["description", "id_number", "signaling_type", "status"]

class VPLSCircuitEndpointFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )

    device = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Device.objects.all(),
        to_field_name='name',
        label='Device',
    )

    interface = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Interface.objects.all(),
        to_field_name='name',
        label='Interface',
    )

    service_template = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=VPLSServiceTemplate.objects.all(),
        to_field_name='name',
        label='Service Template',
    )

    tag = TagFilter()

    class Meta:
        model = VPLSCircuitEndpoint
        fields = ["name", ]


class VPLSServiceTemplateFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )

    class Meta:
        model = VPLSServiceTemplate
        fields = ["name", "description", "ether_type", "tagging", "action", "vlan_id"]

class EVPNEndpointFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )

    device = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Device.objects.all(),
        to_field_name='name',
        label='Device',
    )

    sub_interface = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Interface.objects.all(),
        to_field_name='name',
        label='Interface',
    )
    class Meta:
        model = EVPNEndpoint
        fields = ["name",]

class EVPNCircuitFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )


    class Meta:
        model = EVPNCircuit

        fields = ["circuit_id", "end_point","description"]

class EVPNCircuitEndpointFilterSet(django_filters.FilterSet):

    
    class Meta:
        model = EVPNCircuitEndpoint

        fields = ['circuit', 'end_point']

#EVPN Multihome
class EVPNMultihomeEndpointFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )
    system_mac = django_filters.CharFilter(
        method='search',
        label='Search',
    )

    device = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Device.objects.all(),
        to_field_name='name',
        label='Device',
    )

    interface = django_filters.ModelMultipleChoiceFilter(
        field_name='device__id_number',
        queryset=Interface.objects.all(),
        to_field_name='name',
        label='Interface',
    )
    class Meta:
        model = EVPNMultihomeEndpoint
        fields = ["name","system_mac", "device", "interface"]
    
class EVPNMultihomeFilterSet(django_filters.FilterSet):
    name = django_filters.CharFilter(
        method='search',
        label='Search',
    )
    system_mac = django_filters.CharFilter(
        method='search',
        label='Search',
    )
    end_points = django_filters.ModelMultipleChoiceFilter(
        field_name='end_point__id_number',
        queryset=EVPNMultihomeEndpoint.objects.all(),
        to_field_name='name',
        label='end_points',
    )
    class Meta:
        model = EVPNMultihome
        fields = ["name","system_mac","end_points"]
    