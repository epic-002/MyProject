from django.shortcuts import redirect, render,HttpResponse,get_object_or_404
from .models import Register,Events
# Create your views here.

def login(request):
    if 'user_id' in request.session:
        return redirect('home')
    if request.method == 'POST':
        user_name = request.POST.get("user_name")
        password = request.POST.get("password")
        x=Register.objects.get(user_name=user_name,password=password)
        print(x)
        if x is not None:
            request.session['user_id'] = x.id 
            print(user_name)
            return redirect('home')
        else:
            return render(request,'login.html',{'error':'username and password are incorrect'})
    return render(request,'login.html')

def register(request):
    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        c_password = request.POST.get('c_password')

        if password != c_password :
            return render(request,'register.html',{'error':'Passwords do not macth'})

        if Register.objects.filter(user_name=user_name).exists():
            return render(request,'register.html',{'error':'Username is already used'})
        
        user = Register(user_name=user_name,email=email,password=password)
        user.save()
        return redirect('login')
    else:
        return render(request,'register.html')

def home(request):
    if 'user_id' in request.session:

        session_id = request.session.session_key  #just for fun
        user = request.session.get('user_id')   #  ''
        print(session_id,'=',user)              #just for fun
        e=Events.objects.all()
        return render(request,'home.html',{'e':e})
    return redirect('login')

def my_events(request):
    if 'user_id' in request.session:
        my_id = request.session.get('user_id')
        events = Events.objects.filter(user=my_id)
        return render(request, 'my_event.html',{'events':events})
    return redirect('logout')

def event_delete(request,event_id):
    event = get_object_or_404(Events,id=event_id)
    event.delete()
    return redirect('my_event')


def add_event(request):
    if 'user_id' in request.session: 
        print("session:",request.session)

        u_id = request.session.get('user_id')
        print("user id in session:",u_id)
        user = Register.objects.get(id = u_id)
        if request.method =='POST':
            name = request.POST.get('event_name')
            date = request.POST.get('event_date')
            time = request.POST.get('event_time')
            loca = request.POST.get('event_location')

            add = Events(
                user = user,
                event_name = name,
                event_date = date,
                event_time = time,
                event_location = loca,
            )
            add.save()
            return redirect('my_event')
        return render(request,'add_event.html')
    return redirect('logout')

def profile(request):
    if 'user_id' in request.session:
        u_id=request.session.get('user_id')
        u=Register.objects.get(id=u_id)
        return render(request, "profile.html",{'u':u})
    return redirect('logout')

def update(request,update_id):
    user = Register.objects.get(id=update_id) #create a object
    print(update_id,"looi")
    if request.method == 'POST':
        name = request.POST.get('user_name')  #save template data into a instence
        email = request.POST.get('email')
        password = request.POST.get('password')

        user.user_name=name  #change the object inside value by instence value
        user.email=email
        user.password=password

        user.save()  #save the object
#there for the object change the inside of model 🥲
    return redirect("profile")

def logout(request):
    if 'user_id' in request.session:
        request.session.flush()
        return redirect('/')
    


