from django.shortcuts import render,redirect
from .models import*
def home(request):
   
    return render(request,'home.html')
    
   
def reg(request):
    if request.method=="POST":
        firstname1=request.POST.get("firstName")
        secondname1=request.POST.get("secondName")
        email1=request.POST.get("email")
        phonenumber1=request.POST.get("phoneNo")
        password1=request.POST.get("password")
        con_password1=request.POST.get("con_password")
        
        
        if (password1==con_password1):
            if Registeration.objects.filter(email=email1).exists():
                messages.info(request,'email already exists')
            else:
                data=Registeration(email=email1,password=password1,firstname=firstname1,secondname=secondname1,phonenumber=phonenumber1,con_password=con_password1)
                data.save()
            return redirect('pranav')
        else:
            messages.info(request,'password not match')    
    
    return render(request,'reg.html')
def pranav(request):
    if request.method=="POST":
        email1=request.POST.get('email')
        password1=request.POST.get('password')
        try:
            user=Registeration.objects.get(email=email1,password=password1)
            return redirect('home2')
        except Registeration.DoesNotExist:
            error_message="invaid email or password"   
            return render(request,'pranav.html',{'error_message': error_message}) 
          
    return render(request,'pranav.html')    
def about(request):
    return render(request,'about.html')  
def contact(request):
    return render(request,'contact.html')  
def home2(request):
    return render(request,'home2.html')                
def prodho(request):
    return render(request,'prodho.html')  
def proreg(request):
    if request.method=="POST":
        cname1=request.POST.get("cname")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        budget1=request.POST.get("budget")
        link1=request.POST.get("link")
        dat=prodregi(cname=cname1,mail=mail1,number=number1,desc=desc1,budget=budget1,link=link1,)
        dat.save()

    return render(request,'proreg.html')     
def actho(request):
    return render(request,'actho.html')        
def actreg(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=atrregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'actreg.html') 
def acrreg(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=actregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'acrreg.html')   
def acrho(request):
    return render(request,'acrho.html')   
def dirreg(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=dirregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'dirreg.html')   
def dirho(request):
    return render(request,'dirho.html')   
def stoho(request):
    return render(request,'stoho.html') 
def store(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=storegi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'store.html') 
def dirho(request):
    return render(request,'dirho.html') 
def musho(request):
    return render(request,'musho.html')
def musre(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=musregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'musre.html')
def dopho(request):
    return render(request,'dopho.html')
def dopre(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=dopregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'dopre.html')
def soure(request):
    if request.method=="POST":
        ame1=request.POST.get("ame")
        ail1=request.POST.get("ail")
        dname1=request.POST.get("dname")
        number1=request.POST.get("number")
        linka1=request.POST.get("linka")
        gender1=request.POST.get("gender")

        dt=souregi(ame=ame1,ail=ail1,dname=dname1,number=number1,linka=linka1,gender=gender1)
        dt.save()
    return render(request,'soure.html')
def souho(request):
    return render(request,'souho.html')
def edi(request):
    return render(request,'edi.html')
def edire(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        gender1=request.POST.get("gender")
        link1=request.POST.get("link")
        datas=ediregi(name=name1,mail=mail1,number=number1,desc=desc1,gender=gender1,link=link1,)
        datas.save()
    return render(request,'edire.html')
def dirpro(request):
    return render(request,'dirpro.html')
def stypro(request):
    return render(request,'stypro.html')
def muspro(request):
    return render(request,'muspro.html')
def actpro(request):
    return render(request,'actpro.html')
def doppro(request):
    return render(request,'doppro.html')
def atrpro(request):
    return render(request,'atrpro.html')
def sopro(request):
    return render(request,'sopro.html')
def edpro(request):
    return render(request,'edpro.html')
def aptm(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        phno1=request.POST.get("phno")
        convince1=request.POST.get("convince")
        appointee1=request.POST.get("appointee")
        data=appointment(name=name1,mail=mail1,phno=phno1,convince=convince1,appointee=appointee1)
        data.save()
    return render(request,'aptm.html')    
def dub(request):
    return render(request,'dub.html')
def service(request):
    return render(request,'service.html')
def studio(request):
    return render(request,'studio.html')
def stutic(request):
    if request.method=="POST":
        Name1=request.POST.get("Name")
        mail1=request.POST.get("mail")
        phno1=request.POST.get("phno")
        tic_id1=request.POST.get("tic_id")
        time1=request.POST.get("time")
        data=stu_app(Name=Name1,mail=mail1,phno=phno1,tic_id=tic_id1,time=time1)
        data.save()
    return render(request,'stutic.html')    
def fcty(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        mail1=request.POST.get("mail")
        phno1=request.POST.get("phno")
        tic_id1=request.POST.get("tic_id")
        time1=request.POST.get("time")
        data=fcity(name=name1,mail=mail1,phno=phno1,tic_id=tic_id1,time=time1)
        data.save()
    return render(request,'fcty.html')
def distri(request):
    return render(request,'distri.html')
def studin(request):
    return render(request,'studin.html')    
def congra(request):
    return render(request,'congra.html')    
def moy(request):
    return render(request,'moy.html')   
def other(request):
    return render(request,'other.html') 
def gallary(request):
    return render(request,'gallary.html')     
def utu(request):
    return render(request,'utu.html')  
def film(request):
    return render(request,'film.html')          
def prodpro(request):
    return render(request,'prodpro.html')    
def utureg(request):
    if request.method=="POST":
        cname1=request.POST.get("cname")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        budget1=request.POST.get("budget")
        link1=request.POST.get("link")
        dat=utube(cname=cname1,mail=mail1,number=number1,desc=desc1,budget=budget1,link=link1,)
        dat.save()
    return render(request,'utureg.html')       
def othre(request):
    if request.method=="POST":
        cname1=request.POST.get("cname")
        mail1=request.POST.get("mail")
        number1=request.POST.get("number")
        desc1=request.POST.get("desc")
        budget1=request.POST.get("budget")
        link1=request.POST.get("link")
        dat=distribution(cname=cname1,mail=mail1,number=number1,desc=desc1,budget=budget1,link=link1,)
        dat.save()
    return render(request,'othre.html')     
def c4d(request):
    if request.method=="POST":
        name1=request.POST.get("name")
        email1=request.POST.get("email")
        phone1=request.POST.get("phone")
        date1=request.POST.get("date")
        time1=request.POST.get("time")
        message1=request.POST.get("message")
        data=c4dt(name=name1,email=email1,phone=phone1,date=date1,time=time1,message=message1)
        data.save()
    return render(request,'c4d.html')    


# Create your views here.
