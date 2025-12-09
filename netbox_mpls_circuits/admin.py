from django.contrib import admin
from .models import VPLSCircuit


# @admin.register(VPLSCircuit)
# class MPLSCircuitAdmin(admin.ModelAdmin):
#     list_display = ("name", "description", "id_number", "signaling_type", "endpoints", "status")
#
#     def endpoints(self, obj):
#         return "\n".join([a.visitor_name for a in obj.VPLSCircuit.all()])