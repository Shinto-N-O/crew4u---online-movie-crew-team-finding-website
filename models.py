from django.db import models

# Create your models here.
class Registeration(models.Model):
    firstname=models.CharField(max_length=20)
    secondname=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    phonenumber=models.CharField(max_length=20)
    password=models.CharField(max_length=20)
    con_password=models.CharField(max_length=20)
    def __str__(self):
        return self.email
class prodregi(models.Model):
    cname=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    budget=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    def __str__(self):
        return self.mail
    class Meta:
        db_table='prodregi'
class souregi(models.Model):
    ame=models.CharField(max_length=20)
    dname=models.CharField(max_length=20)
    ail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    linka=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.ame
    class Meta:
        db_table='souregi'    
class dirregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='dirregi'  
class storegi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='storegi'          
class musregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='musregi'
class actregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='actregi'        
class atrregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='atrregi'  
class dopregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='dopregi'   
class ediregi(models.Model):
    name=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    gender=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='ediregi'         
class appointment(models.Model):
    name=models.CharField(max_length=20)
    appointee=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    phno=models.CharField(max_length=20)
    convince=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='appointment'                        
class fcity(models.Model):
    name=models.CharField(max_length=20)
    tic_id=models.CharField(max_length=20)
    time=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    phno=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='fcity'    
class stu_app(models.Model):
    Name=models.CharField(max_length=20)
    tic_id=models.CharField(max_length=20)
    time=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    phno=models.CharField(max_length=20)
    def __str__(self):
        return self.tic_id
    class Meta:
        db_table='stu_app'    
class c4dt(models.Model):
    name=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    time=models.CharField(max_length=20)
    date=models.CharField(max_length=20)
    phone=models.CharField(max_length=20)
    message=models.CharField(max_length=20)
    def __str__(self):
        return self.name
    class Meta:
        db_table='c4dt'        
class distribution(models.Model):
    cname=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    budget=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    def __str__(self):
        return self.cname
    class Meta:
        db_table='distribution'            
class utube(models.Model):
    cname=models.CharField(max_length=20)
    mail=models.CharField(max_length=20)
    number=models.CharField(max_length=20)
    desc=models.CharField(max_length=20)
    budget=models.CharField(max_length=20)
    link=models.CharField(max_length=20)
    def __str__(self):
        return self.cname
    class Meta:
        db_table='utube'                        