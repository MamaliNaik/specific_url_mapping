from django.urls import path
from MCA.views import *
app_name='MCA'
urlpatterns=[
    path('function/',function,name='function'),
]

