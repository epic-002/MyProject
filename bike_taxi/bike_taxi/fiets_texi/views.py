from django.shortcuts import render,redirect,HttpResponse,get_object_or_404
from . models import *
from datetime import datetime
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.urls import reverse



# Create your views here.
def index(request):
    return render(request,'main_index.html')

def logout_view(request):
    return render(request,'user_sign.html')

def userhome(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        if request.method == "POST":
            pick = request.POST.get('pick', None)
            new_booking = taxi(
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                pick_up=request.POST.get('pick'),
                drop_off=request.POST.get('drop'),
                date=request.POST.get('date')
            )
            new_booking.save()  # Get the pick-up location from the form submission
      
            if pick:
            # Corrected: Pass pick_up as an argument to reverse()
                url = reverse('imp', kwargs={'pick_up': pick})
                return redirect(url)
    # If it's a GET request, show the form
        return render(request, 'userhome.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})
    return redirect('user_sign')
    
    

def about(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        return render(request,'about.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})

def blog(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        return render(request,'blog.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})

def contact(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        return render(request,'contact.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})

def cart(request):
    return render(request,'cart.html')

def bike(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        return render(request,'car.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})

def pricing(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        return render(request,'pricing.html', {'user': juser, 'pic': juser.pic.url if juser.pic else None})

def admin_home(request):
    return render(request,'admin_home.html')

#driver

from django.shortcuts import redirect
from .models import driver

def driverhome(request):
    if 'email' in request.session:
        email = request.session['email']
        
        if email:
            try:
                # Attempt to retrieve the driver object with the email
                juser = driver.objects.get(email=email)
                return render(request, 'driverhome.html', {'driver': juser, 'pic': juser.pic.url if juser.pic else None})
            except driver.DoesNotExist:
                # If no driver is found with the email, redirect to the driver sign-up page or show an error
                return redirect('driver_sign')  # Adjust the redirection URL if necessary
        else:
            return redirect('driver_sign')  # Handle the case where email is not in session
    else:
        return redirect('driver_sign')  # Handle the case where email is missing in session


def driver_about(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = driver.objects.get(email=email)
        return render(request,'driver_about.html' , {'driver': juser, 'pic': juser.pic.url if juser.pic else None})
    
def driver_blog(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = driver.objects.get(email=email)
        return render(request,'driver_blog.html' , {'driver': juser, 'pic': juser.pic.url if juser.pic else None})
    
def driver_contact(request):
    if 'email' in request.session:
        email = request.session['email']
        juser = driver.objects.get(email=email)
        return render(request,'driver_contact.html' , {'driver': juser, 'pic': juser.pic.url if juser.pic else None})
    
def driver_profile(request):
    if'email' in request.session:
        mail=request.session['email']
        print(mail)
        u=driver.objects.get(email=mail)
    return render(request,'driver_profile.html',{'driver':u})

def driver_edit(request,eid):
    driveredit=driver.objects.get(id=eid)
    d = driver.objects.get(id=eid)
    if request.method=="POST":    
        name=request.POST.get('name') 
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        password=request.POST.get('password')
        pic=request.FILES.get('pic')
        address=request.POST.get('address')
        # password_c=request.POST.get('password_c')
        licence_no=request.POST.get('licence_no')
        location=request.POST.get('location')

        try:
            driveredit.name=name
            driveredit.age=age
            driveredit.gender=gender
            driveredit.phone=phone
            driveredit.email=email
            driveredit.password=password
            driveredit.address=address
            # driveredit.password_c=password_c
            driveredit.licence_no=licence_no
            driveredit.location=location
        except Exception as e:
            print(e)

        if pic:
            driveredit.pic=pic

        request.session['email'] = driveredit.email
        driveredit.save()    

        return redirect('driver_profile')
    return render(request,'driver_edit.html',{'driver_edit':driveredit})
    
def cart_list(request):
    # Fetch the user's cart items
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        cart_items = icart.objects.filter(user=juser)

        return render(request, 'cart_list.html', {'cart_items': cart_items})
    else:
        return redirect('login')
    
def user_register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        email = request.POST.get('email')
        password = request.POST.get('password')
        pic = request.FILES.get('pic')
        password_c = request.POST.get('password_c')
        
        # Check if the passwords match
        if password != password_c:
            alert = "<script>alert('Passwords do not match!');window.location.href = '/user_register/';</script>"
            return HttpResponse(alert)
        
        try:
            usrd = user.objects.get(email=email)
            print(usrd)  # type: ignore
            alert = "<script>alert('User already exists!');window.location.href = '/user_register/';</script>"
            return HttpResponse(alert)
        except Exception as e:
            print(e)
        obj = user(name=name, age=age, gender=gender, phone=phone, address=address, email=email, password=password, password_c=password_c ,pic=pic)
        obj.save()
        return redirect('user_sign')
    else:
        return render(request, 'user_register.html')



def login(request):
    
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            usrd = user.objects.get(email=email, password=password)

        except user.DoesNotExist:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/user_sign/';</script>"
            return HttpResponse(alert)

        if usrd:
                request.session['email'] = email
                alert = "<script>alert('Success');window.location.href='/userhome/';</script>"
                return redirect('user_inside')
        
        else:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/user_sign/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'user_sign.html')
    
def user_inside(request):
    return render(request,'user_inside.html')

def userlist(request):
    u=user.objects.all()
    return render(request,'userlist.html',{'u':u})

def deleteuser(request,id):
    u=user.objects.get(id=id)
    u.delete()
    return redirect('userlist') 

def profile(request):
    if 'email' in request.session:
        mail=request.session['email']
        print(mail)
        u=user.objects.get(email=mail)
    return render(request,'profile.html',{'user':u})
    
   

def edit(request,eid):
    edit=user.objects.get(id=eid)
    if request.method=="POST":    
        name=request.POST.get('name') 
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        password=request.POST.get('password')
        pic=request.FILES.get('pic')
        address=request.POST.get('address')
        password_c=request.POST.get('password_c')

        edit.name=name
        edit.age=age
        edit.gender=gender
        edit.phone=phone
        edit.email=email
        edit.password=password
        edit.address=address
        edit.password_c=password_c

        if pic:
            edit.pic=pic
        edit.save()
        return redirect('profile')

    return render(request,'edit.html',{'edit':edit})

def driver_register(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        email=request.POST.get('email')
        password=request.POST.get('password')
        licence_no=request.POST.get('licence_no')
        location=request.POST.get('location')
        pic=request.FILES.get('pic')
        password_c=request.POST.get('password_c')
        driver(name=name,age=age,gender=gender,phone=phone,address=address,email=email,password=password,licence_no=licence_no,location=location,pic=pic,password_c=password_c).save()
        return redirect('driver_sign')
    return render(request,'driver_register.html')
    
def driverlogin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            usrd = driver.objects.get(email=email, password=password)

        except driver.DoesNotExist:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/driver_sign/';</script>"
            return HttpResponse(alert)

        if usrd:
                request.session['email'] = email
                alert = "<script>alert('Success');window.location.href='/driverhome/';</script>"
                return redirect('driver_inside')
        
        else:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/driver_sign/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'driver_sign.html')
    
def add_bike(request):
    if request.method == 'POST':
        # Handle the form submission
        bike_id = request.POST.get('bike_id')
        bike_model = request.POST.get('bike_model')
        bike_brand = request.POST.get('bike_brand')
        bike_year = request.POST.get('bike_year')
        contact_person = request.POST.get('contact_person')
        features = request.POST.get('features')
        rentperday = request.POST.get('rentperday')
        bike_pic = request.FILES.get('bike_pic')
        fromdate = request.POST.get('fromdate')
        todate = request.POST.get('todate')

        bike = ibike(

            bike_id = bike_id,  
            bike_model = bike_model,
            bike_brand = bike_brand,
            bike_year = bike_year,
            contact_person = contact_person,
            features = features,
            rentperday = rentperday,
            bike_pic = bike_pic,
            fromdate = fromdate,
            todate = todate,
        )
        bike.save()

        return redirect('car')  # Redirect to the product list or a success page
    return render(request, 'add_bike.html')  

def edit_bike(request,eid):
    edit=ibike.objects.get(id=eid)
    print('hi')
    if request.method=="POST":
        contact_person=request.POST.get('contact_person')
        features=request.POST.get('features')
        rentperday=request.POST.get('rentperday')
        fromdate=request.POST.get('fromdate')
        todate=request.POST.get('todate')

        if not fromdate and not todate :
            edit.contact_person=contact_person
            edit.features=features
            edit.rentperday=rentperday
            edit.save()
            return redirect('bikelist')
        elif not fromdate :
            edit.contact_person=contact_person
            edit.features=features
            edit.rentperday=rentperday
            edit.todate=todate
            edit.save()
            return redirect('bikelist')
        elif not todate :
            edit.contact_person=contact_person
            edit.features=features
            edit.rentperday=rentperday
            edit.fromdate=fromdate
            edit.save()
            return redirect('bikelist')
        else:
            edit.contact_person=contact_person
            edit.features=features
            edit.rentperday=rentperday
            edit.fromdate=fromdate
            edit.todate=todate
            edit.save()
            return redirect('bikelist')
    return render(request,'edit_bike.html',{'e':edit})

def addproduct(request):
    if request.method == 'POST':
        # Handle the form submission
        product_id = request.POST.get('product_id')
        product_name = request.POST.get('product_name')
        category = request.POST.get('category')
        stock = request.POST.get('stock')
        price = request.POST.get('price')
        description = request.POST.get('description')
        status = request.POST.get('status')
        product_image = request.FILES.get('product_image')  # Handling the image file

        # Create a new product instance and save it
        product = models.Product(
            product_id=product_id,
            product_name=product_name,
            category=category,
            stock=stock,
            price=price,
            description=description,
            status=status,
            product_image=product_image,
        )
        product.save()

        return redirect('admin_home')  # Redirect to the product list or a success page

    return render(request, 'addproduct.html') 

def report(request):
    if request.method == 'POST':
            
        name = request.POST.get('name')
        email = request.POST.get('email')
        complaint_type = request.POST.get('complaint_type')
        complaint_description = request.POST.get('complaint_description')
            
        complaint(name=name,email=email,complaint_type=complaint_type,complaint_description=complaint_description).save()
    return render(request,'contact.html')
    
def  bike_list(request):
    bike=ibike.objects.all()
    return render(request,'car.html',{'bike':bike})

def add_cart(request,pid):
    if 'email' in request.session:
        email=request.session.get('email')
        us=user.objects.get(email=email)
        products=ibike.objects.get(id=pid)  
        print("hello",email) 

        if request.method == "POST":
            quantity = request.POST.get('quantity')
            quantity=int(quantity)
            total_price = Decimal(request.POST.get('total'))
            start = request.POST.get('start')
            end = request.POST.get('end')
            cart_item,created=icart.objects.get_or_create(user=us,products=products,defaults={'quantity':quantity,'total_price':total_price} )
            if not created:
                cart_item.quantity = quantity
                cart_item.total_price=total_price
                cart_item.start=start
                cart_item.end=end
                cart_item.save()

                return redirect('cart_list')
            try:
                bike = hist(
                    user = us,  
                    email = us.email,
                    product = products.bike_id,
                    total = total_price,
                    date = start,
                    edate = end,
                    
                )
                bike.save()
                return redirect('car')
            except Exception as e:
                print(e)
        
        else:
            return render(request,'cart.html',{'prd':products})
    else:
        return redirect('user_sign')
    
from django.contrib.auth import logout
import razorpay # type: ignore
from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse
from django.conf import settings
# from razorpay.errors import BadRequestError
from django.views.decorators.csrf import csrf_exempt

def initiate_payment(request,cid):
    email = request.session['email']
    if email:
        crt=icart.objects.get(id=cid)
        am=crt.total_price
        amount = int(am)*100 
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))
        payment_order = client.order.create({'amount': amount, 'currency': 'INR', 'payment_capture': '1'})
        order_id = payment_order['id']
        juser = user.objects.get(email=email)
        buyer_data = {
            'buyer': {
                'id': juser.id,
                'name': juser.name,
                'email': juser.email,
                'phone': juser.phone,
                # Add other fields as needed
            }
        }
        response_data = {'order_id': order_id, 'amount': amount}
        response_data.update(buyer_data)
        return JsonResponse(response_data, encoder=DjangoJSONEncoder)
    else:
        return redirect('log')
    

from decimal import Decimal   
@csrf_exempt
def confirm_payment(request, order_id, payment_id,crti_id):
    print('Confirm payment')
    try:
        print('Payment ID:', payment_id)
        print('order_id:', order_id)
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))
        payment = client.payment.fetch(payment_id)
        print('Payment:', payment['order_id'])
        print('payment', payment)
        if payment['order_id'] == order_id and payment['status'] == 'captured':
            pemail = payment.get('email')
            amount = payment.get('amount')
            amount_in_rupees = Decimal(amount) / Decimal(100)  

            if pemail:
                usr = user.objects.get(email=pemail)
                crts=icart.objects.get(id=crti_id)
                fom=hist.objects.get(user=usr,product=crts.products.bike_id)
                p=ibike.objects.get(id=crts.products.id)
                print(p)
                prd=crts.products
                trns=Transaction(user=usr,products=prd,amount=amount_in_rupees,quantity=crts.quantity,order_id=order_id)
                trns.save()
                fom.pstatus='Approved'
                fom.save()
                crts.delete()
                p.delete()
                return redirect('car')

            else:
               return JsonResponse({'status': 'failure', 'error': 'User email not found'})
        else:
            print(payment['status'])
            return JsonResponse({'status': 'failure', 'error': 'Payment status not captured'})
    except Exception as e:
        print('Error:', str(e))
        return redirect('userhome')

def search_taxi(request):

    if request.method=='post':
        ail=request.POST.get('email')
        phone=request.POST.get('phone')
        no=request.POST.get('no')
        pick_up=request.POST.get('pick_up')
        drop_off=request.POST.get('drop_off')
        date=request.POST.get('date')
        try:
            toaxi=taxi(email=ail,phone=phone,no=no,pick_up=pick_up,drop_off=drop_off,date=date).save()
        except Exception as e:
            print(e)

        return redirect('')
    return render('userhome')

def status(request,id):
    try:
        ap=driver.objects.get(id=id)
        if ap.status==False:
            ap.status=True
            ap.save()
            return redirect('driverhome')
        else:
            ap.status=False
            ap.save()
            return redirect('driverhome')
    except:
        return render(request,'cart.html')
    
def req_list(request):
    u=user.objects.all()
    # Fetch the user's cart items
    if request.method == 'POST':
        email=request.POST.get('email')

        juser = user.objects.get(email=user)
        cart_items = icart.objects.filter(user=juser)

        return render(request, 'rent_list.html', {'req_list': cart_items})    
    else:
        return redirect('req_list')
    
def admin_sign(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            usrd = admino.objects.get(email=email, password=password)

        except admino.DoesNotExist:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/admin_sign/';</script>"
            return HttpResponse(alert)

        if usrd:
                request.session['email'] = email
                alert = "<script>alert('Success');window.location.href='/driverhome/';</script>"
                return redirect('admin_home')
        
        else:
            alert = "<script>alert('Invalid Email or Password');window.location.href='/admin_sign/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'admin_sign.html')

from django.shortcuts import render
from .models import icart, user,ibike

from django.shortcuts import render
from .models import icart, user, ibike


def approve(request, id, user_email):
    # Get the cart item and approve it
    cart_item = get_object_or_404(icart, id=id)
    cart_item.status = 'Approved'
    cart_item.save()
    bike_id = cart_item.products.bike_id  # Assuming `products` relates to a bike model
    user_id= cart_item.user.name
    total_price = cart_item.total_price
    send_mail(
                subject='Your Unique Booking Details',
                message=(
                    f'Dear {user_id},\n\n'
                    f"Your booking for Bike ID {bike_id} has been approved.\n"
                    
                    f"Total Price: ${total_price}\n"
                    f'approved,buy it from cart'
                    f'Regards,\nYour Application Team'
                ),
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user_email],
                
            )
    return redirect('list_carts')



def reject(request, id):
    # Get the cart item and reject it
    cart_item = get_object_or_404(icart, id=id)
    cart_item.status = 'Rejected'
    cart_item.save()
    return redirect('list_carts')

from django.shortcuts import redirect, render, get_object_or_404
from .models import icart, user

def list_all_carts(request):
    users = user.objects.all()
    users_cart_list = []
    
    for u in users:
        cart_items = icart.objects.filter(user=u).select_related('products')
        cart_data = []
        for item in cart_items:
            cart_data.append({
                'id': item.id,  # Include the cart item ID for actions
                'bike_id': item.products.bike_id,
                'start': item.start,
                'end': item.end,
                'total_price': item.total_price,
                'status': item.status,
            })
        users_cart_list.append({
            'user_email': u.email,
            'cart': cart_data
        })
    
    return render(request, 'list_carts.html', {'users_cart': users_cart_list})




from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import icart

def generate_pdf(request, cart_id):
    cart = icart.objects.get(id=cart_id)
    template = get_template('cart_pdf_template.html')
    context = {'cart': cart}
    html = template.render(context)
    
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="cart_{cart.id}.pdf"'
    
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF', status=500)
    return response

import requests
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from math import radians, sin, cos, sqrt, atan2

def get_nearby_locations(location_name, radius_km=30):
    """Get nearby locations using OpenStreetMap Nominatim API"""
    try:
        # Get coordinates for the input location
        base_url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": location_name,
            "format": "json",
            "addressdetails": 1,
            "limit": 1
        }
        headers = {
            "User-Agent": "YourApp/1.0"  # Required by Nominatim
        }
        
        response = requests.get(base_url, params=params, headers=headers)
        data = response.json()
        
        if not data:
            return []
            
        base_lat = float(data[0]['lat'])
        base_lon = float(data[0]['lon'])
        
        # Get area around the location
        area_url = f"https://nominatim.openstreetmap.org/reverse"
        area_params = {
            "lat": base_lat,
            "lon": base_lon,
            "format": "json",
            "zoom": 100,  # Administrative level for nearby areas
            "addressdetails": 1
        }
        
        area_response = requests.get(area_url, params=area_params, headers=headers)
        area_data = area_response.json()
        
        # Extract nearby areas from address details
        nearby_areas = []
        if 'address' in area_data:
            for key, value in area_data['address'].items():
                if key in ['city', 'town', 'village', 'suburb', 'neighbourhood',]:
                    nearby_areas.append(value.lower())
        
        return nearby_areas
        
    except Exception as e:
        print(f"Error fetching locations: {str(e)}")
        return []
def imp(request,pick_up):
    pick=pick_up
    print(pick)

    return render(request, 'display_products_loc.html', {'pick_up': pick})
@csrf_exempt
def get_nearby_shops(request):
    
    if request.method == "POST":
        user_location = request.POST.get("location", "").lower()
        
        try:
            # Get nearby areas using the API
            nearby_areas = get_nearby_locations(user_location)
            print(nearby_areas)
            
            # Include user's location in search
            search_locations = [user_location] + nearby_areas
            print(search_locations)
            
            # Find shops in these locations
            nearby_shops = []
            for location in search_locations:
                shops = driver.objects.filter(location__icontains=location)
                for shop in shops:
                    if shop.id not in [s['shop_id'] for s in nearby_shops]:  # Avoid duplicates
                        nearby_shops.append({
                            "shop_id": shop.id,
                            "shop_name": shop.name,
                            "shop_location": shop.location,
                            "shop_phone": shop.phone,
                            "status": shop.status,
                            "id": shop.id

                        })
            
            return JsonResponse({"shops": nearby_shops})
            
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    
    return render(request, 'display_products_loc.html')


def user_logout(request):
    request.session.flush()  # Clears all session data
    # Redirect to login page
    return redirect('user_sign')

def driver_logout(request):
    request.session.flush()
    return redirect('driver_sign')

def driver_inside(request):
    return render(request,'driver_inside.html')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_sign')

from .models import Service, user, driver

def servicer(request,id):
    if 'email' in request.session:
        email=request.session.get('email')
        us=user.objects.get(email=email)
        products=driver.objects.get(id=id)
        kimboy = taxi.objects.filter(email=email).order_by('-id').first()
        print("kimbouy",kimboy)

        if request.method == "POST":
            quantity = request.POST.get('quantity')
            quantity=int(quantity)
            total_price = Decimal(request.POST.get('total'))
            start = request.POST.get('start')
            end = request.POST.get('end')
            cart_item,created=Service.objects.get_or_create(user=us,products=products,start=start,end=end,defaults={'quantity':quantity,'total_price':total_price} )
            if not created:
                cart_item.quantity = quantity
                cart_item.total_price=total_price
                cart_item.start=start
                cart_item.end=end
                cart_item.save()
            try:
                notification = noti(
                    user=us,
                    dri=products,
                    pickup=start,
                    dropoff=end,
                    amount=total_price
                )
                notification.save()
                return redirect('servicelist')
            
            except Exception as e:

                print("hellow",e)
            

            
            return redirect('servicelist')
        
        else:
            return render(request,'servicecart.html',{'prd':products,'kimboy':kimboy})
    else:
        return redirect('user_sign')

def  myrides(request):
    if 'email' in request.session:
        email=request.session.get('email')
        bike=taxi.objects.filter(email=email)
        return render(request,'myrides.html',{'bike':bike})
    return render(request,'user_sign.html')
def servicelist(request):
    # Fetch the user's cart items
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        cart_items = Service.objects.filter(user=juser)

        return render(request, 'servicelist.html', {'cart_items': cart_items})
    else:
        return redirect('login')
    


from django.contrib.auth import logout
import razorpay # type: ignore
from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse
from django.conf import settings
# from razorpay.errors import BadRequestError
from django.views.decorators.csrf import csrf_exempt









def initiate_payments(request,cid):
    email = request.session['email']
    if email:
        crt=Service.objects.get(id=cid)
        am=crt.total_price
        amount = int(am)*100 
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))
        payment_order = client.order.create({'amount': amount, 'currency': 'INR', 'payment_capture': '1'})
        order_id = payment_order['id']
        juser = user.objects.get(email=email)
        buyer_data = {
            'buyer': {
                'id': juser.id,
                'name': juser.name,
                'email': juser.email,
                'phone': juser.phone,
                # Add other fields as needed
            }
        }
        response_data = {'order_id': order_id, 'amount': amount}
        response_data.update(buyer_data)
        return JsonResponse(response_data, encoder=DjangoJSONEncoder)
    else:
        return redirect('log')
    

from decimal import Decimal   
@csrf_exempt
def confirm_payments(request, order_id, payment_id,crti_id):
    print('Confirm payment')
    try:
        print('Payment ID:', payment_id)
        print('order_id:', order_id)
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))
        payment = client.payment.fetch(payment_id)
        print('Payment:', payment['order_id'])
        print('payment', payment)
        if payment['order_id'] == order_id and payment['status'] == 'captured':
            pemail = payment.get('email')
            amount = payment.get('amount')
            amount_in_rupees = Decimal(amount) / Decimal(100)  

            if pemail:
                usr = user.objects.get(email=pemail)
                crts=Service.objects.get(id=crti_id)
                star=crts.start
                end=crts.end
                prd=crts.products
                trns=Transactions(user=usr,products=prd,amount=amount_in_rupees,quantity=crts.quantity,order_id=order_id,start=star,end=end)
                trns.save()
                crts.delete()
                return redirect('userhome')

            else:
               return JsonResponse({'status': 'failure', 'error': 'User email not found'})
        else:
            print(payment['status'])
            return JsonResponse({'status': 'failure', 'error': 'Payment status not captured'})
    except Exception as e:
        print('Error:', str(e))
        return redirect('userhome')

def previousrides(request):
    # Fetch the user's cart items
    if 'email' in request.session:
        email = request.session['email']
        juser = user.objects.get(email=email)
        cart_items = Transactions.objects.filter(user=juser)

        return render(request, 'previousrides.html', {'cart_items': cart_items})
    

from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Feedbacks, Transactions, driver
import json

# View to save feedback
def feedbacks(request, transaction_id):
    transaction = get_object_or_404(Transactions, pk=transaction_id)
    print("hii",transaction)
    driver_instance = transaction.products 
    print("hii",transaction) # Assuming 'products' is the related driver
    
    if request.method == 'POST':
        feedback_text = request.POST.get('feedback_text')
        
        if feedback_text:
            
            # Create and save feedback
            feedback = Feedbacks(
                transaction=transaction,
                driver=driver_instance,
                feedback_text=feedback_text,
            )
            feedback.save()

            # Redirect to a success page or back to the transaction details page
            return redirect('userhome')  # Adjust as necessary for your project
        
        else:
            return render(request, 'feedback.html', {
                'transaction': transaction,
                'driver': driver_instance,
                'error_message': 'Feedback text cannot be empty!',
            })
    
    return render(request, 'feedback.html', {'transaction': transaction, 'driver': driver_instance})


def rides(request):
    bike=Transactions.objects.all()
    return render(request,'rides.html',{'bike':bike})
def driverlist(request):
    bike=driver.objects.all()
    return render(request,'driverlist.html',{'bike':bike})

def delete_driver(request, id):
    driver_instance = get_object_or_404(driver, id=id)
    driver_instance.delete()
    return redirect('driverlist')

def bikelist(request):
    bike=ibike.objects.all()
    return render(request,'bikelist.html',{'bike':bike})

def delete_bike(request,bike_id):
    bike = get_object_or_404(ibike,id=bike_id)
    bike.delete()
    return redirect(bikelist)

def histlist(request):
    h=hist.objects.all()
    return render(request,'record_rent.html',{'h':h})

def fblist(request):
    if 'email' in request.session:
        email = request.session['email'] 
        l=Feedbacks.objects.all()
    return render(request,'fblist.html',{'h':l})

def delete_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedbacks, pk=feedback_id)
    feedback.delete()  # Delete the feedback
    return redirect('fblist')

def driver_nots(request):
    email = request.session.get('email')
    if not email:
        return redirect('driver_sign')
     
    try:
        drive = driver.objects.get(email=email)   
    except driver.DoesNotExist:
        return HttpResponse("Driver not found", status=404)
        
    notifications = Service.objects.filter(products=drive) 
    return render(request, 'driver_nots.html', {'notifications': notifications})

def approve_notification(request, notification_id):
    email = request.session.get('email')

    if not email:
        return redirect('driver_sign') 

    try:
        drir = driver.objects.get(email=email)
    except driver.DoesNotExist:
        return HttpResponse("Driver not found", status=404)

    notification = get_object_or_404(Service, id=notification_id)

    
    
    
    notification.status = 'Approved'
    notification.save()
    return redirect('driver_nots')



def rejected_notification(request, notification_id):
    email = request.session.get('email')

    if not email:
        return redirect('driver_sign') 

    try:
        drir = driver.objects.get(email=email)
    except driver.DoesNotExist:
        return HttpResponse("Driver not found", status=404)

    notification = get_object_or_404(Service, id=notification_id)
    
    notification.status = 'Rejected'
    notification.save()
    return redirect('driver_nots')

from django.core.mail import send_mail
from smtplib import SMTPException
from django.conf import settings
from .models import driver_complaint

def driver_call_back(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        complaint_type=request.POST.get('complaint_type')
        complaint_description=request.POST.get('complaint_description')
        if not email or not complaint_type or not complaint_description:
            alert_message = "<script>alert('Please fill in all required fields.'); window.location.href='/contact';</script>"
            return HttpResponse(alert_message)
        try:
            requestcall= driver_complaint(
                name=name,
                email=email,
                complaint_type=complaint_type,
                complaint_description=complaint_description
            )
            requestcall.save()
              # Send email to admin with the callback request data
            # Email to admin
            send_mail(
                f'recieved a message  {name}',
                f'Name: {name}\nEmail: {email}\Complaint: {complaint_type}\nMessage: {complaint_description}',
                settings.EMAIL_HOST_USER,
                ['projecttaxiwala@gmail.com'],  # Receiver email (admin's email)
                fail_silently=False,
            )
              # Send confirmation email to the user
            send_mail(
                'Thank you for  contacting us!',
                f'Hello {name},\n\nThank you for reaching out. We have received your request and will get back to you within 24 hours.\n\nBest regards,\nThe fiets team',
                settings.EMAIL_HOST_USER,
                [email],  # User's email
                fail_silently=False,
            )
            alert_message = "<script>alert('Thankyou for contacting us'); window.location.href='/driver_contact';</script>"
            return HttpResponse(alert_message)
        except Exception as e:
            print(e)
            alert_message = "<script>alert('Error sending request.Try again later!!'); window.location.href='/driver_contact';</script>"
            return HttpResponse(alert_message)
    else:
        return render(request, 'driver_contact.html')
    
def driv_complist(request):
    obj = driver_complaint.objects.all()
    return render(request,'driv_complist.html',{'obj':obj})

def delete_complaint(request, complaint_id):
    complaint = get_object_or_404(driver_complaint, id=complaint_id)
    complaint.delete()
    return redirect('driv_complist')  

def call_back(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        complaint_type=request.POST.get('complaint_type')
        complaint_description=request.POST.get('complaint_description')
        if not email or not complaint_type or not complaint_description:
            alert_message = "<script>alert('Please fill in all required fields.'); window.location.href='/contact';</script>"
            return HttpResponse(alert_message)
        try:
            requestcall= driver_complaint(
                name=name,
                email=email,
                complaint_type=complaint_type,
                complaint_description=complaint_description
            )
            requestcall.save()
              # Send email to admin with the callback request data
            # Email to admin
            send_mail(
                f'recieved a message  {name}',
                f'Name: {name}\nEmail: {email}\Complaint: {complaint_type}\nMessage: {complaint_description}',
                settings.EMAIL_HOST_USER,
                ['projecttaxiwala@gmail.com'],  # Receiver email (admin's email)
                fail_silently=False,
            )
              # Send confirmation email to the user
            send_mail(
                'Thank you for  contacting us!',
                f'Hello {name},\n\nThank you for reaching out. We have received your request and will get back to you within 24 hours.\n\nBest regards,\nThe fiets team',
                settings.EMAIL_HOST_USER,
                [email],  # User's email
                fail_silently=False,
            )
            alert_message = "<script>alert('Thankyou for contacting us'); window.location.href='/contact';</script>"
            return HttpResponse(alert_message)
        except Exception as e:
            print(e)
            alert_message = "<script>alert('Error sending request.Try again later!!'); window.location.href='/contact';</script>"
            return HttpResponse(alert_message)
    else:
        return render(request, 'contact.html')

def complist(request):
    obj = complaint.objects.all()
    return render(request,'complist.html',{'obj':obj})

def complaint(request, complaint_id):
    complaint = get_object_or_404(complaint, id=complaint_id)
    complaint.delete()
    return redirect('complist') 

def fedlist(request):
    if 'email' in request.session:
        email = request.session['email']
        lop=driver.objects.get(email=email)
        krop=lop.name
        
        l=Feedbacks.objects.filter(driver=krop)
    return render(request,'driver_feed.html',{'h':l})