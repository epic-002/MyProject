
from django.urls import path
from .import views

urlpatterns = [
    path('',views.login,name='login'),
    path('register/',views.register,name='register'),
    path('home/',views.home,name='home'),
    path('add_event/',views.add_event,name='add_event'),
    path('my_event/',views.my_events,name='my_event'),
    path('event_delete/<int:event_id>',views.event_delete,name='event_delete'),
    path('profile/',views.profile,name='profile'),
    path('update/<int:update_id>',views.update,name='update'),
    path('logout/',views.logout,name='logout'),
]