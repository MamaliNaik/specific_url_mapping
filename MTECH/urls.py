from django.urls import path
from MTECH.views import *
app_name='MTECH'
urlpatterns=[
    path('function/',function,name='function'),
]

