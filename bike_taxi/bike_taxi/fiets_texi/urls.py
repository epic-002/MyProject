from django.urls import path
from fiets_texi import views

urlpatterns = [
    path('admin_logout/',views.admin_logout,name='admin_logout'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('blog/',views.blog,name='blog'),
    path('contact/',views.contact,name='contact'),
    path('car/',views.bike_list,name='car'),
    path('pricing/',views.pricing,name='pricing'),
    path('user_register/',views.user_register,name='user_register'),
    path('user_sign/',views.login,name='user_sign'),
    path('userlist/',views.userlist,name='userlist'),
    path('deleteuser/<int:id>',views.deleteuser,name="deleteuser"),
    path('profile/',views.profile,name='profile'),
    path('userhome/',views.userhome,name='userhome'),
    path('edit/<int:eid>',views.edit,name='edit'),
    path('driver_edit/<int:eid>',views.driver_edit,name='driver_edit'),
    path('driver_register/',views.driver_register,name='driver_register'),
    path('servicelist/',views.servicelist,name='servicelist'),

    
    path('add_bike/',views.add_bike,name='add_bike'),
    path('add_cart/<int:pid>/',views.add_cart,name='add_cart'),
    path('cart/',views.cart,name='cart'),
    path('cart_list/',views.cart_list,name='cart_list'),
    path('initiate-payment/<cid>/', views.initiate_payment, name='initiate-payment'),
    path('confirm-payment/<order_id>/<payment_id>/<crti_id>/', views.confirm_payment, name='confirm-payment'),
    path('status/<int:id>/', views.status, name='status'),
    path('admin_home/',views.admin_home,name='admin_home'),
    path('list_carts/',views.list_all_carts,name='list_carts'),
    path('myrides/',views.myrides,name='myrides'),

    path('admin_sign/',views.admin_sign,name='admin_sign'),
    path('approve/<int:id>/<str:user_email>/', views.approve, name='approve'),
    path('reject/<int:id>/',views.reject, name='reject'),

 
    path('cart/<int:cart_id>/pdf/', views.generate_pdf, name='generate_pdf'),
    path('get_nearby_shops/', views.get_nearby_shops, name='get_nearby_shops'),
    path('imp/<str:pick_up>/', views.imp, name='imp'),
    path('cart/<str:cart_id>/pdf/', views.generate_pdf, name='generate_pdf'),

    
    # path('reject_appointment/<int:id>/', views.reject_appointment, name='reject_appointment'),
    # path('approve_appointment/<int:id>/', views.approve_appointment, name='approve_appointment'),
    # path('bookappointment/',views.bookappointment,name='bookappointment'),

# driver

    path('driver_logout/',views.driver_logout,name='driver_logout'),
    path('driver_sign/',views.driverlogin,name='driver_sign'),
    path('driverhome/',views.driverhome,name='driverhome'),
    path('driver_about/',views.driver_about,name='driver_about'),
    path('driver_blog/',views.driver_blog,name='driver_blog'),
    path('driver_contact/',views.driver_contact,name='driver_contact'),
    path('driver_profile/',views.driver_profile,name='driver_profile'),
    path('call_back/',views.call_back,name='call_back'),
    path('driver_call_back/',views.driver_call_back,name='driver_call_back'),
    
    path('service/<int:id>/',views.servicer,name='service'),
    path('servicelist',views.servicelist,name='servicelist'),
    path('initiate-payments/<cid>/', views.initiate_payments, name='initiate-payments'),
    path('confirm-payments/<order_id>/<payment_id>/<crti_id>/', views.confirm_payments, name='confirm-payments'),
    path('previousrides/', views.previousrides, name='previousrides'),
    path('rides/', views.rides, name='rides'),
    path('driverlist/', views.driverlist, name='driverlist'),
    path('bikelist/', views.bikelist, name='bikelist'),
    path('delete_bike/<int:bike_id>',views.delete_bike,name='delete_bike'),
    path('feedback/<int:transaction_id>/', views.feedbacks, name='feedback'),
    path('record_rent/',views.histlist, name='record_rent'),

    path('fblist/', views.fblist, name='fblist'),
    path('driver_feed/', views.fedlist, name='driver_feed'),
    path('feedback_delete/<int:feedback_id>/', views.delete_feedback, name='delete_feedback'),
    path('approve_notification/<int:notification_id>/', views.approve_notification, name='approved_notification'),
    path('rejected_notification/<int:notification_id>/', views.rejected_notification, name='rejected_notification'),
    path('driver_nots/', views.driver_nots, name='driver_nots'),
    path('user_inside/',views.user_inside,name='user_inside'),
    path('driver_inside/',views.driver_inside,name='driver_inside'),
    path('edit_bike/<int:eid>',views.edit_bike,name='edit_bike'),

    path('/logout',views.logout_view,name='logout_view'),

    path('delete_driver/<int:id>/', views.delete_driver, name='delete_driver'),


]
