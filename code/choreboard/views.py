from django.shortcuts import render,redirect
from django.utils import timezone
from django.views.decorators.clickjacking import xframe_options_exempt
import datetime
import calendar
# Create your views here.

from django.http import HttpResponse

from .models import Chore,Doer,ChoreTick

def ratios(chore,doer):
    total = ChoreTick.objects.filter(chore=chore).count()

@xframe_options_exempt
def index(request,day_range=100):
    chores_list = Chore.objects.order_by('ordering')
    doers_list = Doer.objects.all()
    ticks_list = ChoreTick.objects.all()
    curdate = timezone.localdate()
    output = '<!DOCTYPE html><html lang="en-au"><head><title>Choreboard</title><link rel="stylesheet" type="text/css" href="static/choreboard/style.css"><link rel="icon" type="image/png" href="static/choreboard/favicon.png"><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1"></head><body onload="location.hash=\'end\';c=document.getElementById(\'container\');c.scrollBy(c.scrollLeftMax+4000,-4000);window.scrollBy(4000,-4000);"><script src="static/choreboard/logic.js"></script><div id="container"><table><tr style="border:none;"><td rowspan="2" colspan="2" style="border:none;" class="corner"><div><p><a href="admin/choreboard/chore">Edit</a></p></div></td>'
    prev=(curdate - datetime.timedelta(days=day_range)).month
    cnt=0
    for d in range(day_range,-1,-1):
        if((curdate - datetime.timedelta(days=d)).month == prev):
            cnt += 1
        else:
            output += '<td colspan="'+str(cnt)+'" class="headrow1"><div>'+calendar.month_name[prev]+'</div></td>'
            prev = (curdate - datetime.timedelta(days=d)).month
            cnt = 1 
    prev = curdate.month
    output += '<td colspan="'+str(cnt)+'" class="headrow1"><div>'+calendar.month_name[prev]+'</div></td>'
    output += '</tr><tr style="border:none;">'
    for d in range(day_range,-1,-1):
        output += '<td class="headrow2"><div>'
        output += str((curdate - datetime.timedelta(days=d)).day)
        if(d==0):
            output += '<a name="end"></a>'
        output += '</div></td>'
        very_first_row = True
    for chore in chores_list:
        first_row = True
        due_status = chore.due_status()
        for doer in doers_list:
            ticks_narrow_list = list(ticks_list.filter(chore=chore,doer=doer).values_list('tick_time',flat=True))
            output += '<tr class="'
            output += 'status_'+due_status
            if first_row == True and very_first_row == False:
                output += ' first_row'
            output += ' chore_'+str(chore.id)+'">'
            if first_row == True:
                output += '<td rowspan='+str(doers_list.count())+' class="headcol1"><div class="status_'+due_status+' chore_'+str(chore.id)+'"><p>' + chore.chore_name + '</p></div></td>'
            output += '<td class="headcol2" onclick="tick('+str(chore.id)+','+str(doer.id)+',\''+str(curdate)+'\');"><div class="status_'+due_status+' chore_'+str(chore.id)+'"><p>' + doer.doer_name + ' <span class="small_text">'+str(round(chore.ratio(doer)*100))+'%</span></p></div></td>'

            for d in range(day_range,-1,-1):
                dd=curdate-datetime.timedelta(days=d)
                output += '<td class="checkbox'
                checked = False
                if(dd in ticks_narrow_list):
                    output += ' checked'
                    checked = True
                if(dd.weekday()==6):
                    output += ' sunday'
                output +='" onclick="'
                if(checked):
                    output += 'un'
                output +='tick('+str(chore.id)+','+str(doer.id)+',\''+str(dd)+'\');" id="box_'+str(chore.id)+'_'+str(doer.id)+'_'+str(dd)+'"></td>'

            output += '</tr>'
            first_row = False
            very_first_row = False
    output += '</table></div></body></html>'
    return HttpResponse(output)
def tick(request,chore_id,doer_id):
    t = ChoreTick(chore_id = chore_id, doer_id = doer_id)
    t.save()
    #return redirect(request.META['HTTP_REFERER'])
    return redirect('/')

def tick_specific(request,chore_id,doer_id,tick_time):
    t = ChoreTick(chore_id = chore_id, doer_id = doer_id, tick_time = tick_time)
    t.save()
    return HttpResponse(Chore.objects.filter(id=chore_id).first().due_status())

def untick_specific(request,chore_id,doer_id,tick_time):
    ChoreTick.objects.filter(chore_id = chore_id, doer_id = doer_id, tick_time = tick_time).delete()
    return HttpResponse(Chore.objects.filter(id=chore_id).first().due_status())

