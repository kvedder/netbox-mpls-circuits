from django.urls import path
from netbox.views.generic import ObjectChangeLogView
from .models import VPLSCircuit, VPLSServiceTemplate, VPLSCircuitEndpoint, EVPNCircuit, EVPNEndpoint, EVPNMultihomeEndpoint, EVPNMultihome
from django.http import HttpResponse, JsonResponse
from . import views

urlpatterns = [
# VPLSCircuits
path('vplscircuits/', views.VPLSCircuitListView.as_view(), name='vplscircuit_list'),
path('vplscircuits/add/', views.VPLSCircuitAddView.as_view(), name='vplscircuit_add'),
path('vplscircuits/edit/', views.VPLSCircuitBulkEditView.as_view(), name='vplscircuit_bulk_edit'),
path('vplscircuits/<int:pk>/', views.VPLSCircuitView.as_view(), name='vplscircuit'),
path('vplscircuits/<int:pk>/edit/', views.VPLSCircuitEditView.as_view(), name='vplscircuit_edit'),
path('vplscircuits/<int:pk>/delete/', views.VPLSCircuitDeleteView.as_view(), name='vplscircuit_delete'),
path('vplscircuits/delete/', views.VPLSCircuitBulkDeleteView.as_view(), name='vplscircuit_bulk_delete'),
path('vplscircuits/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='vplscircuit_changelog',
     kwargs={'model': VPLSCircuit}),

# ServiceTemplates
path('vplsservicetemplates/', views.VPLSServiceTemplateListView.as_view(), name='vplsservicetemplate_list'),
path('vplsservicetemplates/add/', views.VPLSServiceTemplateAddView.as_view(), name='vplsservicetemplate_add'),
path('vplsservicetemplates/edit/', views.VPLSServiceTemplateBulkEditView.as_view(), name='vplsservicetemplate_bulk_edit'),
path('vplsservicetemplates/<int:pk>/', views.VPLSServiceTemplateView.as_view(), name='vplsservicetemplate'),
path('vplsservicetemplates/<int:pk>/edit/', views.VPLSServiceTemplateEditView.as_view(), name='vplsservicetemplate_edit'),
path('vplsservicetemplates/<int:pk>/delete/', views.VPLSServiceTemplateDeleteView.as_view(), name='vplsservicetemplate_delete'),
path('vplsservicetemplates/delete/', views.VPLSServiceTemplateBulkDeleteView.as_view(), name='vplsservicetemplate_bulk_delete'),
path('vplsservicetemplates/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='vplsservicetemplate_changelog',
     kwargs={'model': VPLSServiceTemplate}),

# # VPLScircuitendpoints
path('vplscircuitendpoints/', views.VPLSCircuitEndpointListView.as_view(), name='vplscircuitendpoint_list'),
path('vplscircuitendpoints/add/', views.VPLSCircuitEndpointAddView.as_view(), name='vplscircuitendpoint_add'),
path('vplscircuitendpoints/<int:pk>/', views.VPLSCircuitEndpointView.as_view(), name='vplscircuitendpoint'),
path('vplscircuitendpoints/<int:pk>/edit/', views.VPLSCircuitEndpointEditView.as_view(), name='vplscircuitendpoint_edit'),
path('vplscircuitendpoints/<int:pk>/delete/', views.VPLSCircuitEndpointDeleteView.as_view(), name='vplscircuitendpoint_delete'),
path('vplscircuitendpoints/delete/', views.VPLSCircuitEndpointBulkDeleteView.as_view(), name='vplscircuitendpoint_bulk_delete'),
path('vplscircuitendpoints/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='vplscircuitendpoint_changelog',
     kwargs={'model': VPLSCircuitEndpoint}),

# EVPN Circuits
path('evpncircuits/<int:pk>/', views.EVPNCircuitView.as_view(), name='evpncircuit'),
path('evpncircuits/', views.EVPNCircuitListView.as_view(), name='evpncircuit_list'),
path('evpncircuits/add/', views.EVPNCircuitAddView.as_view(), name='evpncircuit_add'),
path('evpncircuits/<int:pk>/edit', views.EVPNCircuitEditView.as_view(), name='evpncircuit_edit'),
path('evpncircuits/<int:pk>/delete/', views.EVPNCircuitDeleteView.as_view(), name='evpncircuit_delete'),
path('evpncircuits/delete/', views.EVPNCircuitBulkDeleteView.as_view(), name='evpncircuit_bulk_delete'),
path('evpncircuit/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='evpncircuit_changelog',
     kwargs={'model': EVPNCircuit}),


# EVPN Endpoints
path('evpnendpoints/<int:pk>/', views.EVPNEndpointView.as_view(), name='evpnendpoint'),
path('evpnendpoints/', views.EVPNEndpointListView.as_view(), name='evpnendpoint_list'),
path('evpnendpoints/add/', views.EVPNEndpointAddView.as_view(), name='evpnendpoint_add'),
path('evpnendpoints/<int:pk>/edit', views.EVPNEndpointEditView.as_view(), name='evpnendpoint_edit'),
path('evpnendpoints/<int:pk>/delete/', views.EVPNEndpointDeleteView.as_view(), name='evpnendpoint_delete'),
path('evpnendpoints/delete/', views.EVPNEndpointBulkDeleteView.as_view(), name='evpnendpoint_bulk_delete'),
path('evpnendpoints/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='evpnendpoint_changelog',
     kwargs={'model': EVPNEndpoint}),

#path for ajax device filter on forms
path('ajax/interfaces_for_device/<int:device_id>/', views.get_interfaces_for_device, name='interfaces_for_device'),

#EVPN Multihome Endpoints
path('evpnmultihomeendpoints/<int:pk>/', views.EVPNMultihomeEndpointView.as_view(), name='evpnmultihomeendpoint'),
path('evpnmultihomeendpoints/', views.EVPNMultihomeEndpointListView.as_view(), name='evpnmultihomeendpoint_list'),
path('evpnmultihomeendpoints/add/', views.EVPNMultihomeEndpointAddView.as_view(), name='evpnmultihomeendpoint_add'),
path('evpnmultihomeendpoints/<int:pk>/edit', views.EVPNMultihomeEndpointEditView.as_view(), name='evpnmultihomeendpoint_edit'),
path('evpnmultihomeendpoints/<int:pk>/delete/', views.EVPNMultihomeEndpointDeleteView.as_view(), name='evpnmultihomeendpoint_delete'),
path('evpnmultihomeendpoints/delete/', views.EVPNMultihomeEndpointBulkDeleteView.as_view(), name='evpnmultihomeendpoint_bulk_delete'),
path('evpnmultihomeendpoints/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='evpnmultihomeendpoint_changelog',
     kwargs={'model': EVPNMultihomeEndpoint}),

#EVPN Multihome
path('evpnmultihomes/<int:pk>/', views.EVPNMultihomeView.as_view(), name='evpnmultihome'),
path('evpnmultihomes/', views.EVPNMultihomeListView.as_view(), name='evpnmultihome_list'),
path('evpnmultihomes/add/', views.EVPNMultihomeAddView.as_view(), name='evpnmultihome_add'),
path('evpnmultihomes/<int:pk>/edit', views.EVPNMultihomeEditView.as_view(), name='evpnmultihome_edit'),
path('evpnmultihomes/<int:pk>/delete/', views.EVPNMultihomeDeleteView.as_view(), name='evpnmultihome_delete'),
path('evpnmultihomes/delete/', views.EVPNMultihomeBulkDeleteView.as_view(), name='evpnmultihome_bulk_delete'),
path('evpnmultihomes/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='evpnmultihome_changelog',
     kwargs={'model': EVPNMultihome}),
]

