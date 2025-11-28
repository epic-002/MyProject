from django.db import models

class user(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    gender=models.CharField(max_length=6)
    phone=models.IntegerField()
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=20)
    password_c=models.CharField(max_length=20,null=True)
    pic=models.ImageField(upload_to='pics/',null=True,blank=True)
    address=models.TextField(max_length=50)
    def __str__(self):
        return self.name

    
class driver(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    gender=models.CharField(max_length=10,null=True,blank=True)
    phone=models.IntegerField(null=True,blank=True)
    address=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(unique=True,null=True,blank=True)
    password=models.CharField(max_length=15,null=True,blank=True)
    pic=models.ImageField(upload_to='pics/',null=True,blank=True)
    licence_no=models.CharField(max_length=30,null=True,blank=True)
    password_c=models.CharField(max_length=30,null=True,blank=True)
    status=models.BooleanField(default=False)
    location=models.CharField(max_length=30,null=True,blank=True)
    def __str__(self):
        return self.name

class ibike(models.Model):
    
    bike_id=models.CharField(max_length=50)
    bike_model=models.CharField(max_length=50)
    bike_brand=models.CharField(max_length=50)
    bike_year=models.ImageField()
    contact_person=models.IntegerField()
    features=models.CharField(max_length=200)
    rentperday=models.IntegerField()
    bike_pic=models.ImageField(upload_to='pics/',null=True,blank=True)
    fromdate=models.DateField(null=True,blank=True)
    todate=models.DateField(null=True,blank=True)



class taxi(models.Model):
    email=models.EmailField()
    phone=models.IntegerField()
    pick_up=models.CharField(max_length=100)
    drop_off=models.CharField(max_length=100)
    date=models.DateField(null=True,blank=True)

class complaint(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField(null=True) 
    complaint_type=models.CharField(max_length=50)
    complaint_description=models.CharField(max_length=500)
    
class driver_complaint(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField(null=True) 
    complaint_type=models.CharField(max_length=50)
    complaint_description=models.CharField(max_length=500)
    


class icart(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    products=models.ForeignKey(ibike,on_delete=models.CASCADE)
    quantity=models.PositiveBigIntegerField(default=1)
    total_price=models.IntegerField()
    status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')
    start = models.DateField(null=True,blank=True)
    end = models.DateField(null=True,blank=True)

# Create your models here.

class Transaction(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    products = models.ForeignKey(ibike,on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveBigIntegerField(default=1)
    order_id= models.CharField(max_length=225)
    created_at = models.DateTimeField(auto_now_add=True)

class admino(models.Model):
    password=models.CharField(max_length=30,null=True,blank=True)
    email=models.EmailField()
    
class list(models.Model):
    user=models.ForeignKey(user,models.DO_NOTHING)
    me=models.ForeignKey(icart,models.DO_NOTHING)

class hist(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    email=models.EmailField()
    product=models.CharField(max_length=100)
    total=models.IntegerField()
    date=models.DateField()
    edate=models.DateField(null=True,blank=True)
    pstatus = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved')], default='Pending')
   
    



    

class Service(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    products=models.ForeignKey(driver,on_delete=models.CASCADE)
    quantity=models.PositiveBigIntegerField(default=1)
    total_price=models.IntegerField()
    status = models.CharField(max_length=10, choices=[('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')], default='Pending')
    start = models.CharField(max_length=10,null=True,blank=True)
    end = models.CharField(max_length=10,null=True,blank=True)

class Transactions(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    products = models.ForeignKey(driver,on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveBigIntegerField(default=1)
    order_id= models.CharField(max_length=225)
    created_at = models.DateTimeField(auto_now_add=True)
    start = models.CharField(max_length=10,null=True,blank=True)
    end = models.CharField(max_length=10,null=True,blank=True)


class Feedbacks(models.Model):
    transaction = models.ForeignKey(Transactions, on_delete=models.CASCADE)
    driver=models.CharField(max_length=10,null=True)
    feedback_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class noti(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    dri=models.ForeignKey(driver,on_delete=models.CASCADE)
    pickup=models.CharField(max_length=20)
    dropoff=models.CharField(max_length=20)
    amount=models.IntegerField()
    