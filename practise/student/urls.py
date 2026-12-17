from django.urls import path
from . import views
urlpatterns = [
    path('student/',views.student_info),
    path('calculate/',views.calculate,name='calculate'),
    path('check/',views.evenodd),
    path('inf/',views.display_request),
    path('disjson/',views.displayjson),
    path('rdrcheck/',views.gocalculate),
    path('studentname/<str:name>/',views.studentname),
    path('calculateuser/<int:a>/<int:b>/',views.calculateuser),
    path('search/',views.search),
    path('dynamicdata/',views.studentdynamicdata,name='dynamicdata'),
    path('studentprofile/',views.studentprofile,name='studentprofile'),
    path('',views.home,name='home'),
    path('result/',views.result,name='result'),
    path('student_details/<int:id>/',views.student_details,name='student_details'),
    path('about/',views.about,name='about'),
    path('search/',views.search,name='search')
]