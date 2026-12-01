from django.urls import path
from .views import AdminOnlyView,AuditorOnlyView
from .views import TechnicianOnlyView,UpdateUserView,DeactivateUserView,ResetPasswordView
from .views import AdminOrAuditorView, AdminOrTechnicianView,AdminUserCreateView,CurrentUserView

urlpatterns = [
    path('admin-only/', AdminOnlyView.as_view(), name='admin-only'),
    path('auditor-only/', AuditorOnlyView.as_view(), name='auditor-only'),
    path('technician-only/', TechnicianOnlyView.as_view(), name='technician-only'),
    path('admin-or-auditor/', AdminOrAuditorView.as_view(), name='admin-or-auditor'),
    path('admin-or-technician/', AdminOrTechnicianView.as_view(), name='admin-or-technician'),
    path("users/", AdminUserCreateView.as_view(), name="admin-user-create"),
    path("users/<int:user_id>/", UpdateUserView.as_view(), name="update-user"),
    path("users/<int:user_id>/deactivate/",DeactivateUserView.as_view(),name="deactivate-user"),
    path("users/<int:user_id>/password/",ResetPasswordView.as_view(),name="reset-user-password"),
    path("me/", CurrentUserView.as_view(), name="current-user"),
]