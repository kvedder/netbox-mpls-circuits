from rest_framework import routers
from .views import VPLSCircuitViewSet, VPLSServiceTemplateViewSet, VPLSCircuitEndpointViewSet, EVPNEndpointViewSet, EVPNCircuitViewSet, EVPNCircuitEndpointViewSet, EVPNMultihomeEndpointViewSet, EVPNMultihomeViewSet


router = routers.DefaultRouter()
router.register('vplscircuits', VPLSCircuitViewSet)
router.register('vplsservicetemplates', VPLSServiceTemplateViewSet)
router.register('vplscircuitendpoints', VPLSCircuitEndpointViewSet)
router.register('evpnendpoints', EVPNEndpointViewSet)
router.register('evpncircuits', EVPNCircuitViewSet)
router.register('evpncircuitendpoint', EVPNCircuitEndpointViewSet)
router.register('evpnmultihomeendpoints', EVPNMultihomeEndpointViewSet)
router.register('evpnmultihomes', EVPNMultihomeViewSet)
urlpatterns = router.urls


