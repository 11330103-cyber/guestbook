from django.urls import path
from .views import messagelist,messagedetail,messagecreate

urlpatterns = [
    path('', messagelist.as_view(), name='msg_list'),
    path('<int:pk>/', messagedetail.as_view(), name='msg_view'),
    path('create/', messagecreate.as_view(), name='msg_create'),
]