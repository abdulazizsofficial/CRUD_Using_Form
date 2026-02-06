from django.shortcuts import render,redirect
from myapp.forms import *
from  myapp.models import *

def DepartmentPage(request):
    depdata=DepartmentModel.objects.all()
    context={
        'depdata':depdata,
    }
    return render(request,'deplist.html',context)

def DepartmentAdd(request):
    if request.method=='POST':
        dep_add=Departmentform(request.POST)

        if dep_add.is_valid():
            dep_add.save()
            return redirect('DepartmentPage')
        
    else:
        dep_add=Departmentform()
    context={
        'dep_add':dep_add,
    }
    return render(request,'DepartmentAdd.html',context)


def depedit(request,id):
    deditd=DepartmentModel.objects.get(id=id)
    if request.method=='POST':
        dep_add=Departmentform(request.POST,instance=deditd)

        if dep_add.is_valid():
            dep_add.save()
            return redirect('DepartmentPage')


    dep_add=Departmentform(instance=deditd)
    context={
        'dep_add':dep_add,
    }
    return render(request,'depedit.html',context)

def depdelete(request,id):
    DepartmentModel.objects.get(id=id).delete()
    return redirect('DepartmentPage')


def infoList(request):
    infodata=InfoModel.objects.all()
    context={
        'infodata':infodata,
    }
    return render(request,'infoList.html',context)






def infoaddpage(request):
    if request.method=='POST':
        info_data=InfoModelForm(request.POST)
        if info_data.is_valid():
            info_data.save()
            return redirect('infoList')
    else:
        info_data=InfoModelForm()
    context={
        'info_data':info_data,
    }
    return render(request,'infoaddpage.html',context)


def infoedit(request,id):
    info_data=InfoModel.objects.get(id=id)
    if request.method=='POST':
        info_data=InfoModelForm(request.POST,instance=info_data)
        if info_data.is_valid():
            info_data.save()
            return redirect('infoList')
    else:
        info_data=InfoModelForm(instance=info_data)
    context={
        'info_data':info_data,
    }
    return render(request,'infoedit.html',context)


def infodelete(request,id):
    InfoModel.objects.get(id=id).delete()
    return redirect('infoList')












