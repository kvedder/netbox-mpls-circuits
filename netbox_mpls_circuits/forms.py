from dcim.models import Interface, Device
from .models import VPLSCircuit, VPLSServiceTemplate, SessionStatusChoices, VPLSCircuitEndpoint, EVPNCircuit, EVPNEndpoint, EVPNCircuitEndpoint, EVPNMultihomeEndpoint, EVPNMultihome, EVPNMultihomeThrough
from django.core.exceptions import ValidationError
from django import forms
import re
from django.db.models import Q
from utilities.forms.fields import (
    DynamicModelChoiceField, DynamicModelMultipleChoiceField, TagFilterField,
)

from utilities.forms.widgets import APISelect, APISelectMultiple

from netbox.forms import NetBoxModelForm, NetBoxModelBulkEditForm


class VPLSCircuitForm(NetBoxModelForm):
    name = forms.CharField(
        max_length=64,
        required=False
    )

    description = forms.CharField(
        max_length=500,
        required=False
    )

    id_number = forms.IntegerField(
        required=False
    )

    status = forms.ChoiceField(
        choices=SessionStatusChoices,
        required=False,
        #widget=StaticSelect()
    )

    SIGNALING_TYPE_CHOICES = [
        ('bgp', 'BGP'),
        ('ldp', 'LDP'),
    ]

    signaling_type = forms.ChoiceField(
        choices=SIGNALING_TYPE_CHOICES,
        required=False,
        #widget=StaticSelect()
    )

    endpoints = DynamicModelMultipleChoiceField(
        queryset=VPLSCircuitEndpoint.objects.all(),
        widget=APISelectMultiple(
            api_url='/api/plugins/mpls-circuits/VPLScircuitendpoints/'
        )

    )

    model = VPLSCircuitEndpoint

    class Meta:
        model = VPLSCircuitEndpoint
        fields = [
            "name", "id_number", "description", "endpoints", "status"
        ]
        fieldsets = (
            ('Circuit Info', ("name", "id_number", "description", "endpoints", "signaling_type", "status")),

        )

class VPLSCircuitBulkEditForm(NetBoxModelBulkEditForm):
    name = forms.CharField(
        max_length=64,
        required=False
    )

    description = forms.CharField(
        max_length=500,
        required=False
    )

    id_number = forms.IntegerField(
        required=False
    )

    status = forms.ChoiceField(
        choices=SessionStatusChoices,
        required=False,
        #widget=StaticSelect()
    )

    SIGNALING_TYPE_CHOICES = [
        ('bgp', 'BGP'),
        ('ldp', 'LDP'),
    ]

    signaling_type = forms.ChoiceField(
        choices=SIGNALING_TYPE_CHOICES,
        required=False,
        #widget=StaticSelect()
    )

    endpoints = DynamicModelMultipleChoiceField(
        queryset=VPLSCircuitEndpoint.objects.all(),
        widget=APISelectMultiple(
            api_url='/api/plugins/mpls-circuits/VPLScircuitendpoints/'
        )
    )

    model = VPLSCircuitEndpoint
    nullable_fields = [
        'description',
    ]
class VPLSCircuitEndpointForm(NetBoxModelForm):
    name = forms.CharField(
        max_length=64,
        required=True
    )

    device = DynamicModelChoiceField(
        queryset=Device.objects.all()
    )

    interface = DynamicModelChoiceField(
        queryset=Interface.objects.all(),
        query_params = {
            'device_id': '$device'
        }
    )

    service_template = DynamicModelChoiceField(
        queryset=VPLSServiceTemplate.objects.all(),
        required=True,
        widget=APISelect(
            api_url='/api/plugins/mpls-circuits/VPLSservicetemplates/'
        )
    )

    class Meta:
        model = VPLSCircuitEndpoint
        fields = [
            "name", "device", "interface", "service_template"
        ]


class VPLSServiceTemplateForm(NetBoxModelForm):
    name = forms.CharField(
        max_length=64,
        required=True
    )

    description = forms.CharField(
        max_length=500,
        required=True,
    )

    ETHER_TYPE_CHOICES = [
        ('dot1.q', 'dot1.q'),
        ('dot1.ad', 'dot1.ad'),
    ]

    ether_type = forms.ChoiceField(
        choices=ETHER_TYPE_CHOICES,
        required=True,
        help_text = "dot1.q = QinQ"
    )

    TAGGING_CHOICES = [
        ('untagged', 'Untagged'),
        ('single_tag', 'Single Tag'),
        ('double_tag', 'Double Tag'),
        ('outer_vlan', 'Outer VLAN'),
        ('double_tag', 'Inner VLAN'),
        ('all', 'All'),
        ('none', 'None'),
    ]

    tagging = forms.ChoiceField(
        choices=TAGGING_CHOICES,
        required=True,
        label="Match VLAN Tag Type"
    )

    ACTION_CHOICES = [
        ('push', 'Push'),
        ('pop', 'Pop'),
        ('swap', 'Swap'),
        ('none', 'None'),
    ]

    action = forms.ChoiceField(
        choices=ACTION_CHOICES,
        label="Rewrite Actions",
        help_text="""<strong>Pop:</strong> Pop off the outer VLAN on packets entering the VC, Push the outer VLAN to packets exiting the VC.<br>
                     <strong>Push:</strong> Push the VLAN on packets entering the VC, and Pop the VLAN on packets exiting the VC.<br>
                     <strong>Swap:</strong> (translate): Change the outer VLAN to whats specified for packets entering the VC, and change the outer VLAN to match the 'VLAN ID' field for packets exiting the VC.
                  """
    )

    vlan_id = forms.IntegerField(
        required=False,
        label="VLAN ID",
        help_text="For Matching: Outer VLAN"
    )

    vlan_range = forms.CharField(
        required=False,
        label="VLAN Range",
        help_text="For Matching: Outer VLAN, Inner VLAN"
    )

    def clean(self):
        cleaned_data = self.cleaned_data
        if cleaned_data['vlan_range'] and cleaned_data['vlan_id']:
            raise ValidationError("You can't set a VLAN Range and a VLAN ID, pick one or the other.")

        if " " in cleaned_data['name']:
            raise ValidationError('There can be no spaces in the service template name.')

    class Meta:
        model = VPLSServiceTemplate
        fields = [
            "name", "description", "ether_type", "action", "tagging", "vlan_id", "vlan_range"
        ]

class VPLSServiceTemplateBulkEditForm(NetBoxModelBulkEditForm):
    name = forms.CharField(
        max_length=64,
        required=False
    )

    description = forms.CharField(
        max_length=500,
        required=False,
    )

    ETHER_TYPE_CHOICES = [
        ('dot1.q', 'dot1.q'),
        ('dot1.ad', 'dot1.ad'),
    ]

    ether_type = forms.ChoiceField(
        choices=ETHER_TYPE_CHOICES,
        required=False,
        help_text = "dot1.q = QinQ"
    )

    TAGGING_CHOICES = [
        ('untagged', 'Untagged'),
        ('single_tag', 'Single Tag'),
        ('double_tag', 'Double Tag'),
        ('outer_vlan', 'Outer VLAN'),
        ('double_tag', 'Inner VLAN'),
        ('all', 'All'),
        ('none', 'None'),
    ]

    tagging = forms.ChoiceField(
        choices=TAGGING_CHOICES,
        required=False,
        label="Match VLAN Tag Type"
    )

    ACTION_CHOICES = [
        ('push', 'Push'),
        ('pop', 'Pop'),
        ('swap', 'Swap'),
        ('none', 'None'),
    ]

    action = forms.ChoiceField(
        choices=ACTION_CHOICES,
        required=False,
        label="Rewrite Actions",
        help_text="""<strong>Pop:</strong> Pop off the outer VLAN on packets entering the VC, Push the outer VLAN to packets exiting the VC.<br>
                     <strong>Push:</strong> Push the VLAN on packets entering the VC, and Pop the VLAN on packets exiting the VC.<br>
                     <strong>Swap:</strong> (translate): Change the outer VLAN to whats specified for packets entering the VC, and change the outer VLAN to match the 'VLAN ID' field for packets exiting the VC.
                  """
    )

    vlan_id = forms.IntegerField(
        required=False,
        label="VLAN ID",
        help_text="For Matching: Outer VLAN"
    )

    vlan_range = forms.CharField(
        required=False,
        label="VLAN Range",
        help_text="For Matching: Outer VLAN, Inner VLAN"
    )

    model = VPLSServiceTemplate

    nullable_fields = [
        'vlan_id', 'vlan_range'
    ]


# EVPN Circuits
class EVPNCircuitForm(NetBoxModelForm):
    circuit_id = forms.IntegerField(
        required=True
    )

    description = forms.CharField(
        max_length=500,
        required=False
    )

    end_point = DynamicModelMultipleChoiceField(
        queryset=EVPNEndpoint.objects.all(),
    )

    model = EVPNCircuit


    def clean(self):
        cleaned_data = self.cleaned_data
        circuit_id = cleaned_data.get('circuit_id')
        if circuit_id in [12, 13, 14, 15]:
            raise ValidationError("Circuit ID can not be 12, 13, 14, 15 this are resvered for management")

        end_points = cleaned_data.get('end_point')
        for end_point in end_points:
            if EVPNCircuitEndpoint.objects.filter(end_point=end_point).exclude(circuit=self.instance).exists():
                raise ValidationError(f"{end_point} is already associated with another circuit.")

    # def clean_circuit_id(self):
    #     circuit_id = self.cleaned_data.get('circuit_id')
    #     if circuit_id in [12, 13, 14, 15]:
    #         raise ValidationError("Circuit ID can not be 12, 13, 14, 15 this are resvered for management")
    
    # def clean_end_point(self):
    #     end_points = self.cleaned_data.get('end_point')
    #     for end_point in end_points:
    #         if EVPNCircuitEndpoint.objects.filter(end_point=end_point).exclude(circuit=self.instance).exists():
    #             raise ValidationError(f"{end_point} is already associated with another circuit.")



    class Meta:
        model = EVPNCircuit
        fields = [
            "circuit_id", "description", "end_point"
        ]
        fieldsets = (
            ('Circuit Info', ("circuit_id", "description", "end_point")),

        )

# EVPN End Point
class EVPNEndpointForm(NetBoxModelForm):
    template_name = 'evpnendpoint_form.html'

    name = forms.CharField(
        max_length=64,
        required=False
    )

    description = forms.CharField(
        max_length=500,
        required=False
    )

    device = DynamicModelChoiceField(
        queryset=Device.objects.all(),
    )

    mac_address = forms.CharField(max_length=500, required=False)

    sub_interface = DynamicModelChoiceField(
        queryset=Interface.objects.all(),
        query_params = {
            'device_id': '$device'
        }
    )
    model = EVPNEndpoint

    #VLAN ENCAP
    ENCAPSULATION_TYPE_CHOICES = [
        ('default','default'),
        ('dot1ad', 'dot1ad'),
        ('dot1q', 'dot1q'),
        ('untagged', 'untagged'),

    ]

    encap_vlan_type = forms.ChoiceField(
        choices=ENCAPSULATION_TYPE_CHOICES,
        label="Type"
    )

    #fields can have multiple inner and outer vlan single number and multiple ranges.
    encap_outer_vlanids = forms.CharField(
        max_length=500,
        help_text="Example 401,040,114,012",
        label="Outer VLAN IDs",
        required=False
    )

    encap_outer_vlanranges = forms.CharField(
        max_length=500,
        help_text="Example 100-199,200-208",
        label="Outer VLAN Ranges",
        required=False
    )

    encap_inner_vlanids = forms.CharField(
        max_length=500,
        help_text="Example 401,040,114,012",
        label="Inner VLAN IDs",
        required=False
    )

    encap_inner_vlanranges = forms.CharField(
        max_length=500,
         help_text="Example 100-199,200-208",
         label="Inner VLAN Ranges",
         required=False
    )

    #VLAN OPS
    OPERATIONS_TYPE_CHOICES = [
        ('none', 'none'),
        ('pop','pop'),
        ('pop2tag', 'pop2tag'),
        ('push', 'push'),
        ('translate', 'translate'),

    ]
    oper_type = forms.ChoiceField(
        choices=OPERATIONS_TYPE_CHOICES,
        help_text="""<strong>pop</strong>        Pop off the outer vid on traffic entering the tunnel <br>
                     <strong>pop-2tag</strong>   Pop 2 tags off of the traffic entering the tunnel <br>
                     <strong>push</strong>       Push the outer vid onto traffic entering the tunnel <br>
                     <strong>translate</strong>  Translate the outer vid from one VLAN to another on traffic entering the tunnel""",
        label="Type"
    )

    OPERATIONS_ENCAPSULATION_TYPE_CHOICES = [
        ('none', 'none'),
        ('dot1ad','dot1ad'),
        ('dot1q', 'dot1q'),

    ]
    oper_encap_type = forms.ChoiceField(
        choices=OPERATIONS_ENCAPSULATION_TYPE_CHOICES,
        label="Encapsulation Type",
        required=False
    )
    oper_outer_vlanid = forms.IntegerField(
        required=False,
        help_text='Single Ids only example 40',
        label="Outer VLAN ID"
    )

    oper_outer_vlanrange = forms.CharField(
        max_length=500, 
        required=False,
         help_text="Single Range example 150-160",
         label="Outer VLAN Range"
    )

    oper_inner_vlanid = forms.IntegerField(
        required=False,
        help_text='Single Ids only example 40',
        label="Inner VLAN ID"
    )

    oper_inner_vlanrange = forms.CharField(
        max_length=500, 
        required=False,
        help_text="Single Range example 150-160",
        label="Inner VLAN Range"
    )


    OPERATIONS_TRANSLATE_TYPE_CHOICES = [
        ('','--------------'),
        ('1-to-1', '1-to-1'),
        ('1-to-2', '1-to-2'),
        ('2-to-1', '2-to-1'),
        ('2-to-2', '2-to-2'),
    ]

    oper_translate = forms.ChoiceField(
        choices=OPERATIONS_TRANSLATE_TYPE_CHOICES,
        required=False,
        label="Translation Type"
    )
    def clean(self):
        cleaned_data = self.cleaned_data
        
        mac_pattern = re.compile(r'^([0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})$')
        mac_address = cleaned_data.get('mac_address')

        if mac_address != "":    
            if not mac_pattern.match(mac_address):
                raise forms.ValidationError("MAC address must be a valid MAC Adress in dot format")
        #vlan encap
        format = re.compile(r'^$|^[\d,-]+$')
        encap_outer_vlanids = cleaned_data.get('encap_outer_vlanids')
        encap_outer_vlanranges = cleaned_data.get('encap_outer_vlanranges')
        encap_inner_vlanids = cleaned_data.get('encap_inner_vlanids')
        encap_inner_vlanranges = cleaned_data.get('encap_inner_vlanranges')

        if not format.match(encap_outer_vlanids) \
            or not format.match(encap_outer_vlanranges) \
            or not format.match(encap_inner_vlanids) \
            or not format.match(encap_inner_vlanranges):
                raise ValidationError("A valid format must only have '-' ',' int ")
        
        if not any([encap_outer_vlanids, encap_outer_vlanranges, encap_inner_vlanids,encap_inner_vlanranges]):
            raise ValidationError("At least One Encapsulation Field must be filled out")

        
   
        #vlan op        
        op_type = cleaned_data.get('oper_vlan_type')
        op_outer_vlan_range = cleaned_data.get('oper_outer_vlanrange')
        op_inner_vlan_range = cleaned_data.get('oper_inner_vlanrange')
        op_outer_vlan_id = cleaned_data.get('oper_outer_vlanid')
        op_inner_vlan_id = cleaned_data.get('oper_inner_vlanid')
        oper_encap_type = cleaned_data.get('oper_encap_type')
        if op_type == 'pop' or op_type == 'pop2tag':
            if op_outer_vlan_range or op_inner_vlan_range or op_outer_vlan_id or op_inner_vlan_id:
                raise forms.ValidationError("Ranges must be blank for pop or pop2tag")
            
        elif op_type == 'push':
            op_outer_vlan_range = cleaned_data.get('oper_outer_vlanrange')
            op_outer_vlan_id = cleaned_data.get('oper_outer_vlanid')
            if not op_outer_vlan_range or not op_outer_vlan_id:
                raise forms.ValidationError("Outer Range and ID must be set for push")
            
        elif op_type == 'translate':
            oper_translate = cleaned_data.get('oper_translate')
            if not oper_encap_type:
                raise forms.ValidationError("Encapsulation Type Must be set for translate")
            if oper_translate == '':
                raise forms.ValidationError("Translation must be set if the operation is translate")
            
            if oper_translate == '1-to-1':
                if (not op_outer_vlan_range or not op_outer_vlan_id) and (op_inner_vlan_range or op_inner_vlan_id):
                    raise forms.ValidationError("1-to-1 Must have Outer VLAN Range and ID and must not have Inner VLAN Range and ID")
                
            if oper_translate == '1-to-2':
                if not op_outer_vlan_range or not op_outer_vlan_id or not op_inner_vlan_range or  not op_inner_vlan_id:
                    raise forms.ValidationError("1-to-2 Must have Outer and Inner VLAN Range and IDs")
                
            if oper_translate == '2-to-1':
                if (not op_outer_vlan_range or not op_outer_vlan_id) and (op_inner_vlan_range or op_inner_vlan_id):
                    raise forms.ValidationError("1-to-1 Must have Outer VLAN Range and ID and must not have Inner VLAN Range and ID")
                
            if oper_translate == '2-to-2':
                if not op_outer_vlan_range or not op_outer_vlan_id or not op_inner_vlan_range or not op_inner_vlan_id:
                    raise forms.ValidationError("1-to-2 Must have Outer and Inner VLAN Range and IDs")
            

    class Meta:
        model = EVPNEndpoint
        fields = [
            "name", "description", "device", 'mac_address' ,"sub_interface", "encap_vlan_type", "encap_outer_vlanids", "encap_outer_vlanranges",
            "encap_inner_vlanids", "encap_inner_vlanranges", "oper_type", "oper_encap_type", "oper_outer_vlanid", "oper_outer_vlanrange",
            "oper_inner_vlanid", "oper_inner_vlanrange", "oper_outer_vlanid", "oper_translate"
        ]
        fieldsets = (
            ('End Point Info', ( "name", "description", "device", "mac_address" ,"sub_interface", "encap_vlan_type", "encap_outer_vlanids", "encap_outer_vlanranges",
            "encap_inner_vlanids", "encap_inner_vlanranges", "oper_type", "oper_encap_type", "oper_outer_vlanid", "oper_outer_vlanrange",
            "oper_inner_vlanid", "oper_inner_vlanrange", "oper_outer_vlanid", "oper_translate")),

        )

class EVPNMultihomeEndpointForm(NetBoxModelForm):
    name = forms.CharField(
        max_length=64,
        required=False
    )

    system_mac = forms.CharField(
        max_length=64,
        required=False
    )

    device = DynamicModelChoiceField(
        queryset=Device.objects.all(),
    )

    interface = DynamicModelChoiceField(
        queryset=Interface.objects.all(),
        query_params = {
            'device_id': '$device'
        }
    )

    def clean(self):
        cleaned_data = self.cleaned_data
        mac_pattern = re.compile(r'^([0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})$')
        system_mac = cleaned_data.get('system_mac')

        if not mac_pattern.match(system_mac):
            raise forms.ValidationError("System MAC must be a valid MAC Adress")
        
        
    class Meta:
        model = EVPNMultihomeEndpoint
        fields = [
            "name", "system_mac", "device", "interface"
        ]
        fieldsets = (
            "Multihome info", ("name", "system_mac", "device", "interface")
        )

class EVPNMultihomeForm(NetBoxModelForm):
    name = forms.CharField(
        max_length=64,
        required=False
    )
    system_mac = forms.CharField(max_length=500)
    end_points = DynamicModelMultipleChoiceField(
        queryset=EVPNMultihomeEndpoint.objects.all(),
    )
    def clean(self):
        cleaned_data = self.cleaned_data
        mac_pattern = re.compile(r'^([0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})$')
        system_mac = cleaned_data.get('system_mac')

        if not mac_pattern.match(system_mac):
            raise forms.ValidationError("System MAC must be a valid MAC Adress")
        
        end_points = self.cleaned_data.get('end_points')
        for end_point in end_points:
            if EVPNMultihomeThrough.objects.filter(end_point=end_point).exclude(circuit=self.instance).exists():
                raise ValidationError(f"{end_point} is already associated with another circuit.")
    class Meta:
        model = EVPNMultihome
        fields = ["name", "system_mac", "end_points"]
        fieldsets = (
            "Multihome info", ("name", "system_mac", "end_points")
        )
