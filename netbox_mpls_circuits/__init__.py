from extras.plugins import PluginConfig
from .version import __version__


class NetboxMPLSCircuitsConfig(PluginConfig):
    name = 'netbox_mpls_circuits'
    verbose_name = 'MPLS Circuits'
    description = 'Plugin for Managing VPLS Circuits'
    base_url = 'mpls-circuits'
    version = __version__
    author = 'Ken Vedder / Amplex Internet'
    author_email = 'noc@amplex.net'
    required_settings = []
    min_version = '3.1.0'
    max_version = '3.7.99'
    default_settings = {}


config = NetboxMPLSCircuitsConfig
