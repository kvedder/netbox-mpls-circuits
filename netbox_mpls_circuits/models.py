from django.db import models
from dcim.models import Interface, Device
from ipam.models import VLAN
from utilities.querysets import RestrictedQuerySet
from utilities.choices import ChoiceSet
from django.urls import reverse
from netbox.models import NetBoxModel
from django.core.validators import MaxValueValidator, MinValueValidator
from netbox.models.features import ChangeLoggingMixin, CustomFieldsMixin

from extras.models import TaggedItem
from taggit.managers import TaggableManager

class SessionStatusChoices(ChoiceSet):

    STATUS_OFFLINE = 'offline'
    STATUS_ACTIVE = 'active'
    STATUS_PLANNED = 'planned'
    STATUS_STAGED = 'staged'
    STATUS_INVENTORY = 'inventory'
    STATUS_DECOMISSIONING = 'decomissioning'

    CHOICES = (
        ('offline', 'Offline'),
        ('active', 'Active'),
        ('planned', 'Planned'),
        ('staged', 'Staged'),
        ('inventory', 'Inventory'),
        ('decomissioning', 'Decomissioning'),
    )

    CSS_CLASSES = {
        STATUS_OFFLINE: 'warning',
        STATUS_ACTIVE: 'success',
        STATUS_PLANNED: 'info',
        STATUS_STAGED: 'warning',
        STATUS_INVENTORY: 'info',
        STATUS_DECOMISSIONING: 'warning',

    }



class VPLSServiceTemplate(NetBoxModel):

    name = models.CharField(
        max_length=50,
        unique = True
    )

    description = models.CharField(max_length=500)

    ETHER_TYPE_CHOICES = [
        ('dot1.q', 'dot1.q'),
        ('dot1.ad', 'dot1.ad'),
    ]

    ether_type = models.CharField(
        choices=ETHER_TYPE_CHOICES,
        default='dot1q',
        max_length=15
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

    tagging = models.CharField(
        choices=TAGGING_CHOICES,
        default='untagged',
        max_length=10
    )

    ACTION_CHOICES = [
        ('push', 'Push'),
        ('pop', 'Pop'),
        ('swap', 'Swap'),
        ('none', 'None'),
    ]

    action = models.CharField(
        choices=ACTION_CHOICES,
        default='push',
        max_length=10
    )

    vlan_id = models.PositiveIntegerField(blank=True, null=True, validators=[MinValueValidator(1), MaxValueValidator(4096)])

    vlan_range = models.CharField(blank=True, null=True, max_length=10)

    objects = RestrictedQuerySet.as_manager()

    class Meta:
        verbose_name_plural = 'VPLS Service Templates'
        verbose_name = 'VPLS Service Template'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:vplsservicetemplate', args=[self.pk])


class VPLSCircuitEndpoint(NetBoxModel):
    name = models.CharField(
        max_length=50,
        unique = True
    )

    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        primary_key=False,
        related_name='device',
    )

    interface = models.ForeignKey(
        Interface,
        on_delete=models.CASCADE,
        primary_key=False,
        related_name='interface'
    )

    service_template = models.ForeignKey(
        VPLSServiceTemplate,
        on_delete=models.CASCADE,
        primary_key=False,
        related_name='service_template',
    )

    tags = TaggableManager(through=TaggedItem)

    objects = RestrictedQuerySet.as_manager()

    class Meta:
        verbose_name_plural = 'VPLS Circuit Endpoints'
        verbose_name = 'VPLS Circuit Endpoint'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:vplscircuitendpoint', args=[self.pk])


class VPLSCircuit(NetBoxModel):
    name = models.CharField(max_length=50)

    description = models.CharField(max_length=500)

    id_number = models.IntegerField(unique=True)

    endpoints = models.ManyToManyField(VPLSCircuitEndpoint)

    SIGNALING_TYPE_CHOICES = [
        ('bgp', 'BGP'),
        ('ldp', 'LDP'),
    ]

    signaling_type = models.CharField(
        choices=SIGNALING_TYPE_CHOICES,
        default='bgp',
        max_length=10
    )

    STATUS_TYPE_CHOICES = [
        ('offline', 'Offline'),
        ('active', 'Active'),
        ('planned', 'Planned'),
        ('staged', 'Staged'),
        ('failed', 'Failed'),
        ('inventory', 'Inventory'),
        ('decomissioning', 'Decomissioning'),
    ]

    status = models.CharField(
        choices=SessionStatusChoices,
        default='active',
        max_length=30
    )

    tags = TaggableManager(through=TaggedItem)

    objects = RestrictedQuerySet.as_manager()

    class Meta:
        verbose_name_plural = 'VPLS Circuits'
        verbose_name = 'VPLS Circuit'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:vplscircuit', args=[self.pk])

    def get_status_class(self):
        return SessionStatusChoices.CSS_CLASSES.get(self.status)
    

class EVPNEndpoint(NetBoxModel):
    name = models.CharField(max_length=500)

    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name='evpn_device',
        unique=False
    )
    
    sub_interface = models.ForeignKey(
        Interface,
        on_delete=models.CASCADE,
        related_name='sub_interface',
        unique=False
    )

    mac_address = models.CharField(max_length=500, default='')

    description = models.CharField(max_length=500, default='')

    objects = RestrictedQuerySet.as_manager()
    #vlan encap
    ENCAPSULATION_TYPE_CHOICES = [
        ('default','default'),
        ('dot1ad', 'dot1ad'),
        ('dot1q', 'dot1q'),
        ('untagged', 'untagged'),

    ]
    encap_vlan_type = models.CharField(
        choices=ENCAPSULATION_TYPE_CHOICES,
        default='default',
        max_length=15
    )

    encap_outer_vlanids = models.CharField(max_length=500, null=True, blank=True)

    encap_outer_vlanranges = models.CharField(max_length=500, null=True, blank=True)

    encap_inner_vlanids = models.CharField(max_length=500, null=True, blank=True)

    encap_inner_vlanranges = models.CharField(max_length=500, null=True, blank=True)
    
    #vlan op
    OPERATIONS_TYPE_CHOICES = [
        ('none', 'none'),
        ('pop','pop'),
        ('pop2tag', 'pop2tag'),
        ('push', 'push'),
        ('translate', 'translate'),

    ]
    oper_type = models.CharField(
        choices=OPERATIONS_TYPE_CHOICES,
        default='pop',
        max_length=15
    )


    OPERATIONS_ENCAPSULATION_TYPE_CHOICES = [
        ('none', 'none'),
        ('dot1ad','dot1ad'),
        ('dot1q', 'dot1q'),

    ]
    oper_encap_type = models.CharField(
        choices=OPERATIONS_ENCAPSULATION_TYPE_CHOICES,
        default='none',
        max_length=15
    )

    oper_outer_vlanid = models.IntegerField(null=True, blank=True,)

    oper_outer_vlanrange = models.CharField(max_length=500, null=True, blank=True)

    oper_inner_vlanid = models.IntegerField(null=True, blank=True)

    oper_inner_vlanrange = models.CharField(max_length=500, null=True, blank=True)


    OPERATIONS_TRANSLATE_TYPE_CHOICES = [
        ('1-to-1', '1-to-1'),
        ('1-to-2', '1-to-2'),
        ('2-to-1', '2-to-1'),
        ('2-to-2', '2-to-2'),
    ]

    oper_translate = models.CharField(
        choices=OPERATIONS_TRANSLATE_TYPE_CHOICES,
        default='',
        max_length=15
    )
    objects = RestrictedQuerySet.as_manager()

    class Meta:
        verbose_name_plural = 'EVPN Endpoints'
        verbose_name = 'EVPN Endpoint'
    
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:evpnendpoint', args=[self.pk])
    
    def delete(self, *args, **kwargs):
        # Retrieve all related EVPNCircuitEndpoint instances
        related_circuit_endpoints = EVPNCircuitEndpoint.objects.filter(end_point=self)

        # Delete the EVPNCircuitEndpoint instances
        for circuit_endpoint in related_circuit_endpoints:
            circuit_endpoint.delete()

        # Finally, delete the EVPNEndpoint instance itself
        super().delete(*args, **kwargs)

class EVPNCircuit(NetBoxModel):

    circuit_id = models.IntegerField(unique=True)
    end_point = models.ManyToManyField(EVPNEndpoint, through='EVPNCircuitEndpoint')
    description = models.CharField(max_length=500, default='')


    objects = RestrictedQuerySet.as_manager()



    class Meta:
        verbose_name_plural = 'EVPN Circuits'
        verbose_name = 'EVPN Circuit'
    
    def __str__(self):
        return str(self.circuit_id)

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:evpncircuit', args=[self.pk])
    
    def delete(self, *args, **kwargs):
        endpoints = self.end_point.all()

        for endpoint in endpoints:
            endpoint.delete()

        super().delete(*args, **kwargs)
    
    

class EVPNCircuitEndpoint(NetBoxModel):
    circuit = models.ForeignKey(EVPNCircuit, on_delete=models.CASCADE)
    end_point = models.ForeignKey(EVPNEndpoint, on_delete=models.CASCADE)
    objects = RestrictedQuerySet.as_manager()
    class Meta:
        unique_together = ('circuit', 'end_point')
        constraints = [
            models.UniqueConstraint(fields=['end_point', 'circuit'], name='unique_endpoint_per_circuit')
        ]

class EVPNMultihomeEndpoint(NetBoxModel):
    name = models.CharField(max_length=500)
    system_mac = models.CharField(max_length=500)
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name='evpnmultihome_device',
        unique=False
    )
    
    interface = models.ForeignKey(
        Interface,
        on_delete=models.CASCADE,
        related_name='evpnmultihome_interface',
        unique=False
    )
    objects = RestrictedQuerySet.as_manager()
    
    def __str__(self):
        return str(self.name)

    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:evpnmultihomeendpoint', args=[self.pk])
    
    class Meta:
        verbose_name_plural = 'EVPN Multihome Endpoints'
        verbose_name = 'EVPN Multihome Endpoint'

class EVPNMultihome(NetBoxModel):
    name = models.CharField(max_length=500)
    system_mac = models.CharField(max_length=500, default="")
    end_points = models.ManyToManyField(
        EVPNMultihomeEndpoint, through="EVPNMultihomeThrough"
    )

    def __str__(self):
        return str(self.name)
    
    def get_absolute_url(self):
        return reverse('plugins:netbox_mpls_circuits:evpnmultihome', args=[self.pk])

    class Meta:
        verbose_name_plural = 'EVPN Multihome'
        verbose_name = 'EVPN Multihomes'


class EVPNMultihomeThrough(NetBoxModel):
    circuit = models.ForeignKey(EVPNMultihome, on_delete=models.CASCADE)
    end_point = models.ForeignKey(EVPNMultihomeEndpoint, on_delete=models.CASCADE)
    objects = RestrictedQuerySet.as_manager()
    class Meta:
        unique_together = ('circuit', 'end_point')
        constraints = [
            models.UniqueConstraint(fields=['end_point', 'circuit'], name='unique_endpoint_per_circuit_multihome')
        ]