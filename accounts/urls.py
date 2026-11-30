from django.urls import path
from .views import AdminOnlyView
from .views import AuditorOnlyView
from .views import TechnicianOnlyView
from .views import AdminOrAuditorView, AdminOrTechnicianView

urlpatterns = [
    path('admin-only/', AdminOnlyView.as_view(), name='admin-only'),
    path('auditor-only/', AuditorOnlyView.as_view(), name='auditor-only'),
    path('technician-only/', TechnicianOnlyView.as_view(), name='technician-only'),
    path('admin-or-auditor/', AdminOrAuditorView.as_view(), name='admin-or-auditor'),
    path('admin-or-technician/', AdminOrTechnicianView.as_view(), name='admin-or-technician'),
]