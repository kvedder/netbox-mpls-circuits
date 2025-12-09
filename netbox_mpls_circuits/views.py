from netbox.views import generic
from django.shortcuts import render
from .tables import  VPLSCircuitTable, VPLSServiceTemplateTable, VPLSCircuitEndpointTable, EVPNCircuitTable, EVPNEndpointTable, EVPNMultihomeEndpointTable, EVPNMultihomeTable
from .models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNCircuit, EVPNEndpoint, EVPNMultihomeEndpoint, EVPNMultihome
from django.http import HttpResponse, JsonResponse
# from django.views.generic import View
from .forms import VPLSCircuitForm, VPLSServiceTemplateForm, VPLSCircuitEndpointForm, VPLSServiceTemplateBulkEditForm, VPLSCircuitBulkEditForm, EVPNCircuitForm, EVPNEndpointForm, EVPNMultihomeEndpointForm, EVPNMultihomeForm
from dcim.models import Interface, Device

# VPLS Circuit Views
class VPLSCircuitListView(generic.ObjectListView):
    queryset = VPLSCircuit.objects.all()
    table = VPLSCircuitTable
    actions = ('add', 'import', 'bulk_edit', 'bulk_delete')
    # template_name = 'netbox_mpls_circuits/vplscircuit_list.html'


class VPLSCircuitView(generic.ObjectView):
    queryset = VPLSCircuit.objects.all()
    template_name = 'netbox_mpls_circuits/vplscircuit.html'


class VPLSCircuitAddView(generic.ObjectEditView):
    queryset = VPLSCircuit.objects.all()
    form = VPLSCircuitForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuit_list'


class VPLSCircuitEditView(generic.ObjectEditView):
    queryset = VPLSCircuit.objects.all()
    form = VPLSCircuitForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuit_list'


class VPLSCircuitDeleteView(generic.ObjectDeleteView):
    queryset = VPLSCircuit.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuit_list'

class VPLSCircuitBulkEditView(generic.BulkEditView):
    queryset = VPLSCircuit.objects.all()
    table = VPLSCircuitTable
    form = VPLSCircuitBulkEditForm

class VPLSCircuitBulkDeleteView(generic.BulkDeleteView):
    queryset = VPLSCircuit.objects.all()
    table = VPLSCircuitTable

# VPLS Service Template Views


class VPLSServiceTemplateListView(generic.ObjectListView):
    queryset = VPLSServiceTemplate.objects.all()
    table = VPLSServiceTemplateTable
    actions = ('add', 'import', 'bulk_edit', 'bulk_delete')
    # template_name = 'netbox_mpls_circuits/vplsservicetemplate_list.html'

class VPLSServiceTemplateView(generic.ObjectView):
    queryset = VPLSServiceTemplate.objects.all()
    template_name = 'netbox_mpls_circuits/vplsservicetemplate.html'


class VPLSServiceTemplateAddView(generic.ObjectEditView):
    queryset = VPLSServiceTemplate.objects.all()
    form = VPLSServiceTemplateForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplsservicetemplate_list'


class VPLSServiceTemplateEditView(generic.ObjectEditView):
    queryset = VPLSServiceTemplate.objects.all()
    form = VPLSServiceTemplateForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplsservicetemplate_list'


class VPLSServiceTemplateDeleteView(generic.ObjectDeleteView):
    queryset = VPLSServiceTemplate.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:vplsservicetemplate_list'

class VPLSServiceTemplateBulkEditView(generic.BulkEditView):
    queryset = VPLSServiceTemplate.objects.all()
    table = VPLSServiceTemplateTable
    form = VPLSServiceTemplateBulkEditForm
class VPLSServiceTemplateBulkDeleteView(generic.BulkDeleteView):
    queryset = VPLSServiceTemplate.objects.all()
    table = VPLSServiceTemplateTable
#
# VPLSCircuitEndpoint Views
#
class VPLSCircuitEndpointListView(generic.ObjectListView):
    queryset = VPLSCircuitEndpoint.objects.all()
    table = VPLSCircuitEndpointTable
    # action_buttons = ()
    template_name = 'netbox_mpls_circuits/vplscircuitendpoint_list.html'

class VPLSCircuitEndpointView(generic.ObjectView):
    queryset = VPLSCircuitEndpoint.objects.all()
    template_name = 'netbox_mpls_circuits/vplscircuitendpoint.html'


class VPLSCircuitEndpointAddView(generic.ObjectEditView):
    queryset = VPLSCircuitEndpoint.objects.all()
    form = VPLSCircuitEndpointForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuitendpoint_list'


class VPLSCircuitEndpointEditView(generic.ObjectEditView):
    queryset = VPLSCircuitEndpoint.objects.all()
    form = VPLSCircuitEndpointForm
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuitendpoint_list'


class VPLSCircuitEndpointDeleteView(generic.ObjectDeleteView):
    queryset = VPLSCircuitEndpoint.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:vplscircuitendpoint_list'


class VPLSCircuitEndpointBulkDeleteView(generic.BulkDeleteView):
    queryset = VPLSCircuitEndpoint.objects.all()
    table = VPLSCircuitEndpointTable


#EVPN Circuits
class EVPNCircuitView(generic.ObjectView):
    queryset = EVPNCircuit.objects.all()
    template_name = 'netbox_mpls_circuits/evpncircuit.html'

class EVPNCircuitListView(generic.ObjectListView):
    queryset = EVPNCircuit.objects.all()
    table = EVPNCircuitTable
    actions = ('add', 'import', 'bulk_delete')

class EVPNCircuitAddView(generic.ObjectEditView):
    queryset = EVPNCircuit.objects.all()
    form = EVPNCircuitForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpncircuit_list'

class EVPNCircuitEditView(generic.ObjectEditView):
    queryset = EVPNCircuit.objects.all()
    form = EVPNCircuitForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpncircuit_list'

class EVPNCircuitDeleteView(generic.ObjectDeleteView):
    queryset = EVPNCircuit.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:evpncircuit_list'
    
class EVPNCircuitBulkDeleteView(generic.BulkDeleteView):
    queryset = EVPNCircuit.objects.all()
    table = EVPNCircuitTable

# class EVPNCircuitBulkEditView(generic.BulkEditView):
#     queryset = EVPNCircuit.objects.all()
#     table = EVPNCircuitTable
#     form = VPLSServiceTemplateBulkEditForm

# EVPN Endpoint
class EVPNEndpointView(generic.ObjectView):
    queryset = EVPNEndpoint.objects.all()
    template_name = 'netbox_mpls_circuits/evpnendpoint.html'

class EVPNEndpointListView(generic.ObjectListView):
    queryset = EVPNEndpoint.objects.all()
    table = EVPNEndpointTable
    actions = ('add', 'import', 'bulk_delete')

class EVPNEndpointAddView(generic.ObjectEditView):
    queryset = EVPNEndpoint.objects.all()
    form = EVPNEndpointForm
    template_name = 'netbox_mpls_circuits/evpnendpoint_form.html'
    default_return_url = 'plugins:netbox_mpls_circuits:evpnendpoint_list'


class EVPNEndpointEditView(generic.ObjectEditView):
    queryset = EVPNEndpoint.objects.all()
    form = EVPNEndpointForm
    template_name = 'netbox_mpls_circuits/evpnendpoint_form.html'
    default_return_url = 'plugins:netbox_mpls_circuits:evpnendpoint_list'


class EVPNEndpointDeleteView(generic.ObjectDeleteView):
    queryset = EVPNEndpoint.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:evpnendpoint_list'
    
class EVPNEndpointBulkDeleteView(generic.BulkDeleteView):
    queryset = EVPNEndpoint.objects.all()
    table = EVPNEndpointTable

def get_interfaces_for_device(request, device_id):
    interfaces = Interface.objects.filter(device_id=device_id)
    data = [{"id": interface.id, "name": str(interface)} for interface in interfaces]
    return JsonResponse(data, safe=False)

#EVPN Multihome Endpoint
class EVPNMultihomeEndpointView(generic.ObjectView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    template_name = 'netbox_mpls_circuits/evpnmultihomeendpoint.html'

class EVPNMultihomeEndpointListView(generic.ObjectListView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    table = EVPNMultihomeEndpointTable
    actions = ('add', 'import', 'bulk_delete')

class EVPNMultihomeEndpointAddView(generic.ObjectEditView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    form = EVPNMultihomeEndpointForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihomeendpoint_list'

class EVPNMultihomeEndpointEditView(generic.ObjectEditView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    form = EVPNMultihomeEndpointForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihomeendpoint_list'


class EVPNMultihomeEndpointDeleteView(generic.ObjectDeleteView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihomeendpoint_list'
    
class EVPNMultihomeEndpointBulkDeleteView(generic.BulkDeleteView):
    queryset = EVPNMultihomeEndpoint.objects.all()
    table = EVPNMultihomeEndpointTable

#EVPN Multihome
class EVPNMultihomeView(generic.ObjectView):
    queryset = EVPNMultihome.objects.all()
    template_name = 'netbox_mpls_circuits/evpnmultihome.html'

class EVPNMultihomeListView(generic.ObjectListView):
    queryset = EVPNMultihome.objects.all()
    table = EVPNMultihomeTable
    actions = ('add', 'import', 'bulk_delete')

class EVPNMultihomeAddView(generic.ObjectEditView):
    queryset = EVPNMultihome.objects.all()
    form = EVPNMultihomeForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihome_list'

class EVPNMultihomeEditView(generic.ObjectEditView):
    queryset = EVPNMultihome.objects.all()
    form = EVPNMultihomeForm
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihome_list'


class EVPNMultihomeDeleteView(generic.ObjectDeleteView):
    queryset = EVPNMultihome.objects.all()
    default_return_url = 'plugins:netbox_mpls_circuits:evpnmultihome_list'
    
class EVPNMultihomeBulkDeleteView(generic.BulkDeleteView):
    queryset = EVPNMultihome.objects.all()
    table = EVPNMultihomeTable