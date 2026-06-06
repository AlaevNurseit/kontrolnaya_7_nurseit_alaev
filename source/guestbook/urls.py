from django.urls import path
from guestbook.views import guestbook_list, guestbook_delete, guestbook_update, guestbook_create

urlpatterns = [
    path("guestbook/", guestbook_list, name="guestbook"),
    path("guestbook/update/<int:pk>/", guestbook_update, name="guestbook_update"),
    path("guestbook/delete/<int:pk>/", guestbook_delete, name="guestbook_delete"),
    path("guestbook/create/", guestbook_create, name="guestbook_create"),
]
