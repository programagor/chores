'use strict';
function tick(chore,user,date)
{
	var xhr_tick = new XMLHttpRequest();
	xhr_tick.open('GET','/tick/'+chore+':'+user+':'+date,true);
	xhr_tick.setRequestHeader("Pragma","no-cache");
	xhr_tick.onload = function ()
	{
		var r = xhr_tick.responseText;
		var ch = document.getElementsByClassName('chore_'+chore);
		for(let i of ch){
			var st = i.getAttribute("class").replace("status_red","status_"+r).replace("status_yellow","status_"+r).replace("status_white","status_"+r).replace("status_green","status_"+r);
			i.setAttribute("class",st);
		}
	}
	xhr_tick.send(null);
	var el = document.getElementById('box_'+chore+'_'+user+'_'+date);
	var att = el.getAttribute("class");
	el.setAttribute("class",att+" checked");
	att = el.getAttribute("onclick").replace("tick","untick");
	el.setAttribute("onclick",att);
}

function untick(chore,user,date)
{
	var xhr_untick = new XMLHttpRequest();
	xhr_untick.open('GET','/untick/'+chore+':'+user+':'+date);
	xhr_untick.setRequestHeader("Pragma","no-cache");
	xhr_untick.onload = function ()
	{
		var r = xhr_untick.responseText;
		var ch = document.getElementsByClassName('chore_'+chore);
		for(let i of ch){
			var st = i.getAttribute("class").replace("status_red","status_"+r).replace("status_yellow","status_"+r).replace("status_white","status_"+r).replace("status_green","status_"+r);
			i.setAttribute("class",st);
		}
	}
	xhr_untick.send(null);
	var el = document.getElementById('box_'+chore+'_'+user+'_'+date);
	var att = el.getAttribute("class").replace(" checked","");
	el.setAttribute("class",att);
	att = el.getAttribute("onclick").replace("untick","tick");
	el.setAttribute("onclick",att);
}

function get_last_tick()
{
	var xhr_last = new XMLHttpRequest();
	xhr_last.open('GET','/last_tick');
	xhr_untick
}
