// Moneyfront site script, shared by every page except the game.
// Draws a strip of game map behind each page heading: its own terrain and nations for every page, made the way the game makes maps.
(function(){
 var main=document.querySelector('main'),top=document.querySelector('.top');if(!main||!top||document.querySelector('.hdrmap'))return;
 var seed=0,p=location.pathname;for(var i=0;i<p.length;i++)seed=(seed*31+p.charCodeAt(i))>>>0;seed=seed||7;
 function rnd(){seed^=seed<<13;seed>>>=0;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed/4294967296}
 var eb=document.querySelector('.eyebrow');if(eb)eb.setAttribute('data-g',(10+Math.floor(rnd()*80))+'-N '+(100+Math.floor(rnd()*80))+'-E');
 var W=360,H=64,G=[],gw=13,gh=5;for(var k=0;k<3;k++){var g=[];for(var j=0;j<(gw<<k)*(gh<<k)+((gw<<k)+(gh<<k))*2+4;j++)g.push(rnd());G.push(g)}
 function noise(x,y,k){var w=(gw<<k)+1,fx=x*(gw<<k)/W,fy=y*(gh<<k)/H,x0=Math.floor(fx),y0=Math.floor(fy),tx=fx-x0,ty=fy-y0;tx=tx*tx*(3-2*tx);ty=ty*ty*(3-2*ty);var g=G[k],a=g[y0*w+x0],b=g[y0*w+x0+1],c=g[(y0+1)*w+x0],d=g[(y0+1)*w+x0+1];return a+(b-a)*tx+(c-a+(a-b+d-c)*tx)*ty}
 var c=document.createElement('canvas');c.className='hdrmap';c.setAttribute('aria-hidden','true');c.width=W;c.height=H;var x=c.getContext('2d');if(!x)return;
 var im=x.createImageData(W,H),d=im.data,el=new Float32Array(W*H);
 for(var yy=0;yy<H;yy++)for(var xx=0;xx<W;xx++){var e=noise(xx,yy,0)*.6+noise(xx,yy,1)*.28+noise(xx,yy,2)*.12;el[yy*W+xx]=e}
 // nations: a few seeds on land, each claims the land nearest to it
 var cols=[[0,162,255],[224,80,58],[242,178,51],[155,107,255],[25,195,166],[236,112,170]],seeds=[];
 for(var t=0;t<400&&seeds.length<6;t++){var sx=Math.floor(rnd()*W),sy=Math.floor(rnd()*H);if(el[sy*W+sx]>.5&&el[sy*W+sx]<.68&&seeds.every(function(s){return Math.abs(s[0]-sx)>34}))seeds.push([sx,sy,26+rnd()*22])}
 var own=new Int8Array(W*H).fill(-1);
 for(var q=0;q<W*H;q++){var e2=el[q];if(e2<=.47)continue;var px=q%W,py=(q/W)|0,best=-1,bd=1e9;for(var s=0;s<seeds.length;s++){var dx=px-seeds[s][0],dy=(py-seeds[s][1])*1.6,dd=Math.sqrt(dx*dx+dy*dy)+(noise(px,py,2)-.5)*16;if(dd<seeds[s][2]&&dd<bd){bd=dd;best=s}}own[q]=best}
 for(var q2=0;q2<W*H;q2++){var e3=el[q2],r,g2,b2;
  if(e3<.42){r=27;g2=68;b2=112}else if(e3<.47){var f=(e3-.42)/.05;r=27+20*f;g2=68+43*f;b2=112+56*f}else if(e3<.49){r=216;g2=201;b2=160}
  else if(e3<.66){var f2=(e3-.49)/.17;r=111-26*f2;g2=176-28*f2;b2=74-14*f2}else if(e3<.74){r=141;g2=133;b2=116}else{r=236;g2=240;b2=242}
  var o=own[q2];if(o>=0){var px2=q2%W,edge=(px2>0&&own[q2-1]!==o)||(px2<W-1&&own[q2+1]!==o)||(q2>=W&&own[q2-W]!==o)||(q2<W*H-W&&own[q2+W]!==o),cc=cols[o],m=edge?.4:1;r=cc[0]*m;g2=cc[1]*m;b2=cc[2]*m}
  d[q2*4]=r;d[q2*4+1]=g2;d[q2*4+2]=b2;d[q2*4+3]=255}
 x.putImageData(im,0,0);
 // darken toward the left so the heading stays readable
 var gr=x.createLinearGradient(0,0,W,0);gr.addColorStop(0,'rgba(10,15,12,.9)');gr.addColorStop(.42,'rgba(10,15,12,.55)');gr.addColorStop(1,'rgba(10,15,12,.05)');x.fillStyle=gr;x.fillRect(0,0,W,H);
 c.style.top=top.offsetHeight+'px';document.body.insertBefore(c,main);
})();
