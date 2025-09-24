from django.urls import path
from BSC.views import *
app_name='BSC'
urlpatterns=[
    path('function/',function,name='function'),
]

