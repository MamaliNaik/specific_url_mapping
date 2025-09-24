from django.urls import path
from BCOM.views import *
app_name='BCOM'
urlpatterns=[
    path('function/',function,name='function'),
]

