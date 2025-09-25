from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name="landing-page"),
    path('class/',views.PhoneDataView.as_view(), name= 'working-page')
]