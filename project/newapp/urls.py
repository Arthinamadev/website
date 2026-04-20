from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name="index"),
    path('table/',views.table,name="table"),
    path('form/',views.form,name="form"),
    path('addrec/',views.addrec,name="addrec"),
    path('showdata/',views.showdata,name='showdata'),
    path('about/',views.about,name='about'),
    path('service/',views.service,name='service'),
    path('contact/',views.contact,name='contact'),
    path('showdata/update/<int:id>/', views.update, name="update"),
    path('update/uprec/<int:id>/', views.uprec, name="uprec"),
    path('showdata/delete/<int:id>/', views.delete, name='delete'),
    path('login/', views.login, name="login"),
    path('login_logic/', views.login_logic, name="login_logic"),
    path('logout/', views.signout, name="logout"),
    path('dashboard/', views.dashboard, name="dashboard"),


]
