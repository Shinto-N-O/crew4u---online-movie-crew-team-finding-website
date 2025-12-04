"""pro_matri URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from . import views

urlpatterns = [
    
    path('',views.home,name='home'),
     path('home',views.home,name='home'),
    path('reg',views.reg,name='reg'),
    path('pranav',views.pranav,name='pranav'),
     path('about',views.about,name='about'),
     path('contact',views.contact,name='contact'),
      path('home2',views.home2,name='home2'),
      path('prodho',views.prodho,name='prodho'),
     path('proreg',views.proreg,name='proreg'),
    path('actho',views.actho,name='actho'),
    path('actreg',views.actreg,name='actreg'),
     path('acrreg',views.acrreg,name='acrreg'),
      path('acrho',views.acrho,name='acrho'),
       path('dirho',views.dirho,name='dirho'),
        path('dirreg',views.dirreg,name='dirreg'),
     path('stoho',views.stoho,name='stoho'),
      path('store',views.store,name='store'),
       path('musho',views.musho,name='musho'),
        path('musre',views.musre,name='musre'),
     path('souho',views.souho,name='souho'),
     path('soure',views.soure,name='soure'),
     path('edi',views.edi,name='edi'),
    path('edire',views.edire,name='edire'),
    path('dirpro',views.dirpro,name='dirpro'),
    path('stypro',views.stypro,name='stypro'),
    path('muspro',views.muspro,name='muspro'),
    path('actpro',views.actpro,name='actpro'),
    path('doppro',views.doppro,name='doppro'),
    path('atrpro',views.atrpro,name='atrpro'),
    path('sopro',views.sopro,name='sopro'),
    path('aptm',views.aptm,name='aptm'),
    path('edpro',views.edpro,name='edpro'),
    path('dopho',views.dopho,name='dopho'),
    path('dopre',views.dopre,name='dopre'),
    path('dub',views.dub,name='dub'),
    path('service',views.service,name='service'),
    path('fcty',views.fcty,name='fcty'),
    path('studio',views.studio,name='studio'),
    path('stutic',views.stutic,name='stutic'),
     path('distri',views.distri,name='distri'),
     path('moy',views.moy,name='moy'),
    path('c4d',views.c4d,name='c4d'),
    path('other',views.other,name='other'),
    path('othre',views.othre,name='othre'),
    path('gallary',views.gallary,name='gallary'),
    path('utu',views.utu,name='utu.html'),
    path('utureg',views.utureg,name='utureg.html'),
    path('congra',views.congra,name='congra.html'),
    path('studin',views.studin,name='studin.html'),
    path('film',views.film,name='film.html'),
    path('prodpro',views.prodpro,name='prodpro.html'),


]

