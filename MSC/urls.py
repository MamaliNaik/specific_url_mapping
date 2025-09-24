from django.urls import path
from MSC.views import *
app_name='MSC'
urlpatterns=[
    path('function/',function,name='function'),
]

