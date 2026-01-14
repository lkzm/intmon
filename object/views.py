import json

from celery.result import AsyncResult
from django.shortcuts import render

from object import models
from object.models import Project, System, SysFunction, Alarm
import requests
import object.tasks as tasks

# Create your views here.
def create_project (request, context):
    for x in context['new']:

        sy = models.System.objects.get(pk = context['sys_id'])
        n = x['name']
        i = x['int_id']
        u = sy.proj_base+str(i)
        s = x['status']
        P = models.Project.objects.create(
            syst_id= sy.pk,
            name= n,
            int_id= i,
            url= u,
            status=s,
        )

    return list_project(request)
def list_project(request):
    p = models.Project.objects.all()
    context={
        'projects' : p
    }
    return render(request, 'objects/projects.html', context)
def list_system(request):
    s = models.System.objects.all()
    context = {
        'systems': s
    }
    return render(request, 'objects/systems.html', context)
def check_new (request, context):

    old = []
    new = []
    for x in context['projects']:


        try:
            p = models.Project.objects.get(int_id=x['int_id'])

        except:
            p = None
        if p:
            old.append(p)
        else:
            new.append(x)
    context['old']=old

    context['new']=new
    if not new:
        context['nn'] = True
        return render(request, 'objects/check_new.html', context)
    else:
        newe = tasks.create_new_proj.delay(new)
        context['new']=newe
        return render(request, 'objects/check_new.html', context)




def system(request, sys_id):
    s_id = int(sys_id)

    something = System.objects.get(pk=sys_id)

    f= SysFunction.objects.filter(syst_id=sys_id)

    context = {
        'name' : something.name,
        'api_base': something.api_base,
        'proj_base': something.proj_base,
        'functions' : f
    }
    return render(request, 'objects/system.html', context)
def project(request, p_id):
    p=models.Project.objects.get(pk=p_id)
    s=models.System.objects.get(pk=p.syst_id)
    context = {
        'name' : p.name,
        'system' : s,
        'int_id': p.int_id,
        'url': p.url,
        'status' : p.status
    }
    return render(request, 'objects/project.html', context)
def alarm(request, a_id):
    a = models.Alarm.objects.get(pk=a_id)
    p = models.Project.objects.get(pk=a.proj_id)
    context = {
        'time' : a.time,
        'project': p,
        'type': a.type,
        'details' : a.details,
        'url' : a.url
    }
    return render(request, 'objects/alarm.html', context)
def list_alarms (request):
    a = models.Alarm.objects.all().order_by('time')

    c = []
    for x in a:
        p = models.Project.objects.get(pk=x.proj_id)
        context = {
        'alarm' : x,
        'project' : p
        }
        c.append(context)
    context = {
        'list' : c
    }

    return render(request, 'objects/alarms.html', context)

def populate_from_ext (request, sys_id):
    s = models.System.objects.get(pk=sys_id)
    f = models.SysFunction.objects.get(syst_id=sys_id, name='list_all')

    u = s.api_base+f.url+'&'+s.token


    re = requests.get(str(u))
    t = re.json()

    if (int(sys_id)==2):
        prs = parseSolarEdge(t)
    else:
        prs = []
    context = {
        'projects' : prs,
        'sys_id' : sys_id
    }
    return check_new(request, context)

def parseSolarEdge(req):
    prs=[]

    for x in req['sites']['site']:
        p={}


        p['name']=x['name']
        p['int_id']=x['id']
        p['status']=x['status']
        prs.append(p)
    return prs
def home (request):
    return 0
def update(request):
    return 0