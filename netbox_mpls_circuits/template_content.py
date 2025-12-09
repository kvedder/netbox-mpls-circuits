from extras.plugins import PluginTemplateExtension
from .models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint,  EVPNCircuit, EVPNEndpoint
from .tables import RelatedVPLSCircuitTable, RelatedVPLSServiceTemplateTable, RelatedEVPNCircuitTable, RelatedEVPNEndpointTable

class VPLSCircuitDevice(PluginTemplateExtension):
    model = 'dcim.device'

    def full_width_page(self):
        obj = self.context['object']
        circuits = VPLSCircuit.objects.filter(endpoints__device=obj)
        VPLScircuit_table = RelatedVPLSCircuitTable(circuits)
        return self.render(
            'netbox_mpls_circuits/device_vplscircuit_extend.html',
            extra_context={
                'VPLS_circuit_table': VPLScircuit_table
            }
        )


class VPLSCircuitInterface(PluginTemplateExtension):
    model = 'dcim.interface'

    def full_width_page(self):
        obj = self.context['object']
        circuits = VPLSCircuit.objects.filter(endpoints__interface=obj)
        VPLScircuit_table = RelatedVPLSCircuitTable(circuits)
        return self.render(
            'netbox_mpls_circuits/interface_vplscircuit_extend.html',
            extra_context={
                'VPLS_circuit_table': VPLScircuit_table
            }
        )


class ServiceTemplateDevice(PluginTemplateExtension):
    model = 'dcim.device'

    def full_width_page(self):
        obj = self.context['object']
        eps = VPLSCircuitEndpoint.objects.filter(device=obj)
        sts = []
        for e in eps:
            sts.append(e.service_template)
        VPLSservicetemplate_table = RelatedVPLSServiceTemplateTable(sts)
        return self.render(
            'netbox_mpls_circuits/device_servicetemplate_extend.html',
            extra_context={
                'VPLSservicetemplate_table': VPLSservicetemplate_table
            }
        )


class ServiceTemplateInterface(PluginTemplateExtension):
    model = 'dcim.interface'

    def full_width_page(self):
        obj = self.context['object']
        eps = VPLSCircuitEndpoint.objects.filter(interface=obj)
        sts = []
        for e in eps:
            sts.append(e.service_template)
        VPLSservicetemplate_table = RelatedVPLSServiceTemplateTable(sts)
        return self.render(
            'netbox_mpls_circuits/interface_servicetemplate_extend.html',
            extra_context={
                'VPLSservicetemplate_table': VPLSservicetemplate_table
            }
        )
    
class EVPNCircuitDevice(PluginTemplateExtension):
    model = 'dcim.device'

    def full_width_page(self):
        obj = self.context['object']
        circuits = EVPNCircuit.objects.filter(end_point__device=obj)
        EVPNcircuit_table = RelatedEVPNCircuitTable(circuits)
        return self.render(
            'netbox_mpls_circuits/device_evpncircuit_extend.html',
            extra_context={
                'EVPN_circuit_table': EVPNcircuit_table
            }
        )
    
class EVPNCircuitInterface(PluginTemplateExtension):
    model = 'dcim.interface'

    def full_width_page(self):
        obj = self.context['object']
        circuits = EVPNCircuit.objects.filter(end_point__sub_interface=obj)
        EVPNcircuit_table = RelatedEVPNCircuitTable(circuits)
        return self.render(
            'netbox_mpls_circuits/interface_evpncircuit_extend.html',
            extra_context={
                'EVPN_circuit_table': EVPNcircuit_table
            }
        )

template_extensions = [VPLSCircuitDevice, VPLSCircuitInterface, ServiceTemplateDevice, ServiceTemplateInterface, EVPNCircuitDevice, EVPNCircuitInterface]
