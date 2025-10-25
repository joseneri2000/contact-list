from django.urls import path
from . import views

app_name = "contacts"

urlpatterns = [
    path("", views.list_contacts, name="list"),
    path("new/", views.create_contact, name="create"),
    path("<int:pk>/edit/", views.update_contact, name="update"),
    path("<int:pk>/delete/", views.delete_contact, name="delete"),
]