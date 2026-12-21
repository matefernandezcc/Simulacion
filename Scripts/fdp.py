// FDP/CDP XCAS (CG50)
// sfdp(f,a,b) | sfdp((4-(x-4)^2)/k) | sfdp(cos(x),0,k)
function okn(v)
local vr,vi,tf,ti;
tf:=type(1.0);ti:=type(1);vr:=evalf(re(v));vi:=evalf(im(v));
if (type(vr)==tf or type(vr)==ti) and (type(vi)==tf or type(vi)==ti) and abs(vi)<1e-5 then return 1; fi;
return 0;
ffunction:;
function sfdp(fe,lo="a",hi="a")
local sy,xv,rv,tv,rr,j,ls,uk,ii,ar,ks,cd,f1,l1,h1,bk,bv,fn,d1,d2,d3,c2,c1,c0,fx,ca,cb,cc,hf,kf,sg,xr,hh,kc,cn,ss,sc,v1,v2,df,cr,pt,bx,bm,bn,ef,ot,mt,rh,iv;
sy:=expr("[x,R,MET,DOM,K,fx,Fx,CAN,CC,XR,CHK,xM,EF,x1,y1,INV_U,INV_L,R1,R2,INV_C,RECH_C,INV_G,RECH_G,AREA]");
xv:=sy[0];rv:=sy[1];tv:=expr("tt9");
if type(lo)==type("a") then
ss:=solve(fe=0,xv);rr:=[];
if type(ss)==type([]) then for j from 0 to size(ss)-1 do if has(ss[j],xv)==0 and okn(ss[j])==1 then rr:=append(rr,ss[j]); fi; od; fi;
if size(rr)<2 then return "ERR: dar a,b"; fi;
rr:=sort(rr);lo:=rr[0];hi:=rr[size(rr)-1];
fi;
uk:=0;ls:=concat(lname(fe),concat(lname(hi),lname(lo)));
for j from 0 to size(ls)-1 do if ls[j]!=xv then uk:=ls[j];break; fi; od;
ii:=0;if hi==infinity or hi==+infinity then ii:=1; fi;
ar:=integrate(subst(fe,xv,tv),tv,lo,hi);bk:=0;
if uk!=0 then
ks:=solve(ar=1,uk);
if type(ks)!=type([]) or size(ks)==0 then return "ERR: sin K"; fi;
fn:=0;bv:=0;
for j from 0 to size(ks)-1 do
cd:=ks[j];
if has(cd,uk)==0 and okn(cd)==1 then
f1:=subst(fe,uk,cd);l1:=subst(lo,uk,cd);h1:=subst(hi,uk,cd);
if ii==0 then
if okn(l1)==1 and okn(h1)==1 and evalf(re(h1-l1))>1e-5 then
v1:=evalf(subst(f1,xv,l1+0.3*(h1-l1)));v2:=evalf(subst(f1,xv,l1+0.7*(h1-l1)));
if okn(v1)==1 and okn(v2)==1 and re(v1)>=-1e-5 and re(v2)>=-1e-5 then
if fn==0 or evalf(re(h1-l1))<bv then bk:=cd;fn:=1;bv:=evalf(re(h1-l1)); fi;
fi;
fi;
else
v1:=evalf(subst(f1,xv,l1+1));
if okn(l1)==1 and okn(v1)==1 and re(v1)>=-1e-5 then bk:=cd;fn:=1;break; fi;
fi;
fi;
od;
if fn==0 then bk:=ks[0]; fi;
fe:=subst(fe,uk,bk);lo:=subst(lo,uk,bk);hi:=subst(hi,uk,bk);ar:=1;
fi;
ot:=[[sy[3],[lo,hi]]];
if uk!=0 then ot:=append(ot,[sy[4],uk=bk]); fi;
if uk==0 and abs(evalf(re(ar))-1)>1e-3 then ot:=append(ot,[sy[23],evalf(ar,4)]); fi;
iv:=0;cn:=0;mt:=sy[22];fx:=0;xr:=0;
if ii==0 then
d1:=normal(diff(fe,xv));d2:=normal(diff(d1,xv));d3:=normal(diff(d2,xv));
if d3==0 then
c2:=normal(d2/2);c1:=normal(subst(d1,xv,0));c0:=normal(subst(fe,xv,0));
if normal(fe-(c2*xv^2+c1*xv+c0))==0 then
if c2==0 and c1==0 then
mt:=sy[15];fx:=normal((xv-lo)/(hi-lo));xr:=lo+normal(hi-lo)*rv;iv:=1;
else
if c2==0 then
mt:=sy[16];fx:=normal(integrate(subst(fe,xv,tv),tv,lo,xv));
ca:=normal(c1/2);cb:=c0;cc:=normal(subst(fx,xv,0));
hf:=normal(-cb/(2*ca));kf:=normal(cc-cb^2/(4*ca));
if evalf(ca)>0 then sg:=1; else sg:=-1; fi;
xr:=hf+sg*sqrt(normal((rv-kf)/ca));cn:=ca*(xv-hf)^2+kf;iv:=1;
else
hh:=normal(-c1/(2*c2));kc:=normal(c0-c1^2/(4*c2));cn:=c2*(xv-hh)^2+kc;
if kc==0 then
mt:=sy[19];fx:=normal(c2/3)*(xv-hh)^3+normal(-c2/3*(lo-hh)^3);
xr:=hh+surd(normal(3*rv/c2+(lo-hh)^3),3);iv:=1;
else mt:=sy[20];iv:=-1; fi;
fi;
fi;
fi;
fi;
fi;
if iv==0 then
fx:=integrate(subst(fe,xv,tv),tv,lo,xv);
if has(fx,tv)==0 then
ss:=solve(fx=rv,xv);
if type(ss)==type([]) then
for j from 0 to size(ss)-1 do
sc:=ss[j];
if has(sc,xv)==0 and has(sc,tv)==0 then
v1:=evalf(subst(sc,rv,1/4));v2:=evalf(subst(sc,rv,3/4));
if okn(v1)==1 and okn(v2)==1 and re(v1)<re(v2) and re(v1)>=evalf(lo)-1e-4 then
if ii==1 or re(v2)<=evalf(hi)+1e-4 then mt:=sy[21];xr:=sc;iv:=1;break; fi;
fi;
fi;
od;
fi;
fi;
fi;
if iv==1 then
if ii==1 then rh:=9/10; else rh:=1; fi;
ot:=concat([[sy[2],mt]],append(ot,[sy[5],fe]));
if mt==sy[16] then ot:=append(ot,[sy[8],cn]); fi;
if mt==sy[19] then ot:=append(ot,[sy[7],cn]); fi;
return concat(ot,[[sy[6],fx],[sy[9],xr],[sy[10],[evalf(subst(xr,rv,0),4),evalf(subst(xr,rv,1/2),4),evalf(subst(xr,rv,rh),4)]]]);
fi;
if ii==1 then return "ERR: no inv"; fi;
bx:=lo;bm:=normal(subst(fe,xv,lo));bn:=evalf(re(bm));
v1:=normal(subst(fe,xv,hi));if okn(v1)==1 and evalf(re(v1))>bn then bx:=hi;bm:=v1;bn:=evalf(re(v1)); fi;
df:=normal(diff(fe,xv));
if df!=0 then
cr:=solve(df=0,xv);
if type(cr)==type([]) then
for j from 0 to size(cr)-1 do
pt:=cr[j];
if has(pt,xv)==0 and okn(pt)==1 and evalf(re(pt))>evalf(lo)+1e-5 and evalf(re(pt))<evalf(hi)-1e-5 then
v1:=normal(subst(fe,xv,pt));if okn(v1)==1 and evalf(re(v1))>bn then bx:=pt;bm:=v1;bn:=evalf(re(v1)); fi;
fi;
od;
fi;
fi;
ef:=normal(1/(bm*(hi-lo)));
ot:=concat([[sy[2],mt]],append(ot,[sy[5],normal(fe)]));
if mt==sy[20] then ot:=append(ot,[sy[7],cn]); fi;
return concat(ot,[[sy[11],[bx,bm]],[sy[12],[ef,evalf(100*ef,4)]],[sy[13],lo+normal(hi-lo)*sy[17]],[sy[14],bm*sy[18]]]);
ffunction:;
