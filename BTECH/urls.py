from django.urls import path
from BTECH.views import *
app_name='BTECH'
urlpatterns=[
    path('function/',function,name='function'),
]

