"""
URL configuration for college project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
import BCOM,BSC,BTECH,MBA,MCA,MCOM,MSC,MTECH

urlpatterns = [
    path('admin/', admin.site.urls),
    path('BCOM/',include('BCOM.urls')),
    path('BSC/',include('BSC.urls')),
    path('BTECH/',include('BTECH.urls')),
    path('MBA/',include('MBA.urls')),
    path('MCA/',include('MCA.urls')),
    path('MCOM/',include('MCOM.urls')),
    path('MSC/',include('MSC.urls')),
    path('MTECH/',include('MTECH.urls')),
]
