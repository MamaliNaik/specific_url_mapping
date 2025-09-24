from django.urls import path
from MCOM.views import *
app_name='MCOM'
urlpatterns=[
    path('function/',function,name='function'),
]

