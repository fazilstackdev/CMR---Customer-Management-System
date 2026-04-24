from django.shortcuts import render,redirect
from .models import*
from.forms import OrderForm,CreateUserform,CustomerForm
from django.forms import inlineformset_factory
# Create your views here.
from.filters import Orderfilter
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate


from django.contrib.auth.decorators import login_required
from .decorators import unauthenticated_user,allowed_users,admin_only
from django.contrib.auth.models import Group

@unauthenticated_user

def Register_user(request):
   
        form=CreateUserform()
        if request.method=='POST':
            form=CreateUserform(request.POST)
            if form.is_valid():
                user=form.save()
                username=form.cleaned_data.get('username')
               
                messages.success(request,'your account created successfully'+username)
                return redirect('login')
            
        context={
            'form':form
        }
        
        return render(request,'accounts/register.html',context)

@unauthenticated_user
def Login_user(request):
     
        if request.method=='POST':
            username=request.POST.get('username')
            password=request.POST.get('password')
            
            user=authenticate(request,username=username,password=password)
            if user is not None:
                
                login(request,user)
                return redirect('dashboard')
            else:
                    messages.info(request,'your password or username is incoreact!')
                
            
        return render(request,'accounts/login.html')


def logOut(request):
     logout(request)
     return redirect('login')
 
 
 
 
@login_required(login_url='login')
@allowed_users(allow_users=['customer']) 
def userPage(request):
    order=request.user.customer.order_set.all()
    total_order=order.count()
    delivered=order.filter(status='Deliverd').count()
    pending=order.filter(status='Pending').count()
    
    context={'order':order,
             'total_order':total_order,
        'delivered':delivered,
        'pending':pending
        }
    return render(request,'accounts/user.html')


    

@login_required(login_url='login')
@allowed_users(allow_users=['customer'])
def accountSettings(request):
    customer=request.user.customer
    
    form=CustomerForm(instance=customer)
    if request.method=='POST':
        form=CustomerForm(request.POST,request.FILES,instance=customer)
        if form.is_valid():
            form.save()
            return redirect('user-page')
        
        
    
    context={'form':form,
              'customer': customer,
             }
    return render(request,'accounts/account_setting.html',context)


        
 
@login_required(login_url='login') 
@admin_only
def home(request):
    customer=Customer.objects.all()
    order=Order.objects.all()
    total_customer=customer.count()
    total_order=order.count()
    delivered=order.filter(status='Deliverd').count()
    pending=order.filter(status='Pending').count()
    context={
        'order':order,
        'customer':customer,
        'total_customer':total_customer,
        'total_order':total_order,
        'delivered':delivered,
        'pending':pending
        
    }
    
    
    return render(request,'accounts/dashboard.html',context)


@login_required(login_url='login')

@allowed_users(allow_users=['admin'])
def product(request):
    product=Product.objects.all()
    return render(request,'accounts/products.html',{'products':product})



@login_required(login_url='login')

@allowed_users(allow_users=['admin'])
def customer(request,pk):
    customer=Customer.objects.get(id=pk)
    orders=customer.order_set.all()
    total_order=orders.count()
    myFilter=Orderfilter(request.GET,queryset=orders)
    orders=myFilter.qs
    
    
    context={
        'customer':customer,
        'orders':orders,
        'total_order':total_order,
        'myFilter':myFilter
    }
    return render(request,'accounts/customer.html',context)




@login_required(login_url='login')

@allowed_users(allow_users=['admin'])
def createOrder(request,pk):
    OrderFormSet=inlineformset_factory(Customer,Order,fields=('product','status'),extra=10)
    customer=Customer.objects.get(id=pk)
    # form=OrderForm(initial={'customer':customer })
    formset=OrderFormSet(queryset=Order.objects.none(),instance=customer)
    
    if request.method=='POST':
        formset=OrderFormSet(request.POST,instance=customer)
        if  formset.is_valid():
            formset.save()
            return redirect('/')
        
    context={
        'formset':formset
    }
    
    return render(request,'accounts/order_form.html',context)    
        

                

@login_required(login_url='login')
@allowed_users(allow_users=['admin'])
def updateOrder(request,pk):
    order=Order.objects.get(id=pk)
    form=OrderForm(instance=order)
    if request.method=='POST':
        form=OrderForm(request.POST,instance=order)
        if form.is_valid():
            form.save()
            return  redirect('/')
            
    context={
        'form':form
    } 
    return render (request,'accounts/order_form.html',context)       
   

           
    
@login_required(login_url='login')  
@allowed_users(allow_users=['admin'])  
def deleteOrder(request,pk):
    order=Order.objects.get(id=pk)
    if request.method=='POST':
        order.delete()
        return redirect('/')
    
    context={
        'item':order
    }
    return render(request,'accounts/delete_item.html')

