from django.urls import path
from . import views
urlpatterns = [
    path('student/',views.student_info),
    path('calculate/',views.calculate),
    path('check/',views.evenodd),
    path('inf/',views.display_request),
    path('disjson/',views.displayjson)
]