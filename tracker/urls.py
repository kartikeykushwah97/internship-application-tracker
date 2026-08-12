from django.urls import path
from tracker.views import (home, 
                        application_list, 
                        add_application, 
                        application_detail, 
                        edit_application,
                        delete_application,
                        dashboard,
)

urlpatterns = [
    path('', home, name='home'),
    path('applications/', application_list, name='application_list'),
    path('applications/add/', add_application, name='add_application'),
    path('applications/<int:id>/', application_detail, name='application_detail'),
    path('applications/<int:id>/edit/', edit_application, name='edit_application'),
    path('applications/<int:id>/delete/', delete_application, name='delete_application'),
    path('dashboard/', dashboard, name='dashboard'),
]
