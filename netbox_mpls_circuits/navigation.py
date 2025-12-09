from extras.plugins import PluginMenuButton, PluginMenuItem
from utilities.choices import ButtonColorChoices

menu_items = (

    #VPLSCircuits
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:vplscircuit_list',
        link_text='VPLS Circuits',
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:vplscircuit_add',
                title='Add VPLSCircuit',
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),

    # VPLSCircuitEndpoints
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:vplscircuitendpoint_list',
        link_text='VPLS Circuit Endpoints',
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:vplscircuitendpoint_add',
                title='Add VPLS Circuit Endpoint',
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),

    # ServiceTemplates
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:vplsservicetemplate_list',
        link_text='VPLS Service Templates',
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:vplsservicetemplate_add',
                title='Add Service Template',
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),

    # EVPNCIrcuits
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:evpncircuit_list',
        link_text='EVPN Circuits',
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:evpncircuit_add',
                title="Add EVPN Circuit",
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),

    ),
    
    #EVPN End Points
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:evpnendpoint_list',
        link_text="EVPN End Points",
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:evpnendpoint_add',
                title="Add EVPN End Point",
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),
    #EVPN Multihome
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:evpnmultihome_list',
        link_text="EVPN Multihome",
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:evpnmultihome_add',
                title="Add EVPN Multihome",
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),

    #EVPN Mutlihome Endpoint
    PluginMenuItem(
        link='plugins:netbox_mpls_circuits:evpnmultihomeendpoint_list',
        link_text="EVPN Multihome Endpoint",
        buttons=(
            PluginMenuButton(
                link='plugins:netbox_mpls_circuits:evpnmultihomeendpoint_add',
                title="Add EVPN Multihome Endpoint",
                icon_class='mdi mdi-plus-thick',
                color=ButtonColorChoices.GREEN,
            ),
        ),
    ),

    
)