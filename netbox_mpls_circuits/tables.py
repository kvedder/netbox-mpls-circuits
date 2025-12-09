import django_tables2 as tables
from netbox.tables import BaseTable,NetBoxTable
from netbox.tables.columns import ChoiceFieldColumn, ToggleColumn, TagColumn
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNCircuit, EVPNEndpoint, EVPNMultihomeEndpoint, EVPNMultihome

COL_TENANT = """
 {% if record.tenant %}
     <a href="{{ record.tenant.get_absolute_url }}" title="{{ record.tenant.description }}">{{ record.tenant }}</a>
 {% else %}
     &mdash;
 {% endif %}
 """

# VPLS Circuit Tables


class VPLSCircuitTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()
    endpoints = tables.ManyToManyColumn(linkify_item=True)
    status = ChoiceFieldColumn(
    )

    class Meta(NetBoxTable.Meta):
        model = VPLSCircuit
        fields = ("pk", "name", "id_number", "signaling_type", "endpoints", "status")


class RelatedVPLSCircuitTable(NetBoxTable):
    name = tables.LinkColumn()
    endpoints = tables.ManyToManyColumn(linkify_item=True)
    status = ChoiceFieldColumn(
    )

    class Meta(NetBoxTable.Meta):
        model = VPLSCircuit
        fields = ("pk", "name", "id_number", "signaling_type", "endpoints", "status")

# Service Template Tables


class VPLSServiceTemplateTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()

    class Meta(NetBoxTable.Meta):
        model = VPLSServiceTemplate
        fields = ("pk", "name", "description", "ether_type", "tagging", "action", "vlan_id", "vlan_range")


class RelatedVPLSServiceTemplateTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()

    class Meta(NetBoxTable.Meta):
        model = VPLSServiceTemplate
        fields = ("pk", "name", "description", "ether_type", "tagging", "action", "vlan_id", "vlan_range")


class VPLSCircuitEndpointTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()
    device = tables.LinkColumn()
    interface = tables.LinkColumn()
    service_template = tables.LinkColumn()

    class Meta(NetBoxTable.Meta):
        model = VPLSCircuitEndpoint
        fields = ("pk", "name", "device", "interface", "service_template")

class RelatedVPLSCircuitEndpointTable(NetBoxTable):
    device = tables.LinkColumn()
    interface = tables.LinkColumn()
    service_template = tables.LinkColumn()

    class Meta(NetBoxTable.Meta):
        model = VPLSCircuitEndpoint
        fields = ("pk","name", "device", "interface", "service_template")

#EVPN Tables
class EVPNCircuitTable(NetBoxTable):
    pk = ToggleColumn()
    circuit_id = tables.LinkColumn()
    description = tables.Column()
    end_point = tables.ManyToManyColumn(linkify_item=True)
    
    class Meta(NetBoxTable.Meta):
        model = EVPNCircuit
        fields = ("pk", "circuit_id", "description", "end_point", "action")

class RelatedEVPNCircuitTable(NetBoxTable):
    name = tables.LinkColumn()
    end_point = tables.ManyToManyColumn(linkify_item=True)
    
    class Meta(NetBoxTable.Meta):
        model = EVPNCircuit
        fields = ("circuit_id", "end_point")

#EVPN EndPoint
class EVPNEndpointTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()
    description = tables.Column()
    device = tables.LinkColumn()
    sub_interface = tables.LinkColumn()

    #VLAN encap
    encap_vlan_type = ChoiceFieldColumn()
    
    encap_outer_vlanids = tables.LinkColumn()
    encap_outer_vlanranges = tables.LinkColumn()

    encap_inner_vlanids = tables.LinkColumn()
    encap_inner_vlanranges = tables.LinkColumn()

    #VLAN OP

    oper_type = ChoiceFieldColumn()
    oper_encap_type=  ChoiceFieldColumn()
    oper_outer_vlanid = ToggleColumn()
    oper_outer_vlanrange = tables.LinkColumn()

    oper_inner_vlanid = tables.LinkColumn()

    oper_inner_vlanrange = tables.LinkColumn()
    default_action = ChoiceFieldColumn()
    class Meta(NetBoxTable.Meta):
        model = EVPNEndpoint
        fields = ("pk", "name", "description", "device", "sub_interface", "encap_vlan_type", "encap_outer_vlanids", "encap_outer_vlanranges","encap_inner_vlanranges","oper_type", "oper_encap_type","oper_outer_vlanid", "default_action", "actions")

class RelatedEVPNEndpointTable(NetBoxTable):
    device = tables.LinkColumn()
    sub_interface = tables.LinkColumn()

    class Meta(NetBoxTable.Meta):
        model = EVPNEndpoint
        fields = ("pk","name", "device", "sub_interface")

class EVPNMultihomeEndpointTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()
    system_mac = tables.Column()
    device = tables.LinkColumn()
    interface = tables.LinkColumn()
    
    class Meta(NetBoxTable.Meta):
        model = EVPNMultihomeEndpoint
        fields = ("pk", "name", "system_mac", "device", "interface")

class EVPNMultihomeTable(NetBoxTable):
    pk = ToggleColumn()
    name = tables.LinkColumn()
    end_points = tables.ManyToManyColumn(linkify_item=True)

    class Meta(NetBoxTable.Meta):
        model = EVPNMultihome
        fields = ("pk", "name", "end_points")

