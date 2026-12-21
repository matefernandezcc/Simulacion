// LINEAL Y UNIFORME XCAS (CASIO FX-CG50 <1.5KB)
// slineal(a,b,wa,wb) Ej: ord(150)=2*ord(250)->slineal(150,250,2,1)
//                    Ej: f(35)=3*f(15)      ->slineal(15,35,1,3)
//                    Ej: uniforme [0,10]    ->slineal(0,10)
// spunto(a,b,x0,y0)  Ej: f(2)=0.2 en [2,6]  ->spunto(2,6,2,1/5)

function flin(lo,hi,fa,fb)
 local sy,xv,rv,sl,c0,fx,ca,cb,cc,hf,kf,sg,xre,chk;
 sy:=expr("[x,R,MET,INV_U,INV_L,fa_fb,fx,Fx,CC,XR,CHK]");
 xv:=sy[0];rv:=sy[1];
 if normal(fa-fb)==0 then
  return [[sy[2],sy[3]],[sy[5],[fa,fb]],[sy[6],fa],[sy[7],normal((xv-lo)/(hi-lo))],[sy[9],lo+normal(hi-lo)*rv]];
 fi;
 sl:=normal((fb-fa)/(hi-lo));c0:=normal(fa-sl*lo);fx:=normal(sl*xv+c0);
 ca:=normal(sl/2);cb:=c0;cc:=normal(-(ca*lo^2+cb*lo));
 hf:=normal(-cb/(2*ca));kf:=normal(cc-cb^2/(4*ca));
 if evalf(ca)>0 then sg:=1; else sg:=-1; fi;
 xre:=hf+sg*sqrt(normal((rv-kf)/ca));
 chk:=[evalf(subst(xre,rv,0),4),evalf(subst(xre,rv,1/2),4),evalf(subst(xre,rv,1),4)];
 return [[sy[2],sy[4]],[sy[5],[fa,fb]],[sy[6],fx],[sy[7],normal(ca*xv^2+cb*xv+cc)],[sy[8],ca*(xv-hf)^2+kf],[sy[9],xre],[sy[10],chk]];
ffunction:;

function slineal(lo,hi,wa=1,wb=1)
 local fa,fb;
 if evalf(hi-lo)<=0 or evalf(wa)<0 or evalf(wb)<0 or evalf(wa+wb)<=0 then return "ERR: datos"; fi;
 fa:=normal(2*wa/((wa+wb)*(hi-lo)));fb:=normal(2*wb/((wa+wb)*(hi-lo)));
 return flin(lo,hi,fa,fb);
ffunction:;

function spunto(lo,hi,x0,y0)
 local xm,ym,sl,fa,fb;
 xm:=normal((lo+hi)/2);ym:=normal(1/(hi-lo));
 if evalf(hi-lo)<=0 or normal(x0-xm)==0 then return "ERR: datos"; fi;
 sl:=normal((ym-y0)/(xm-x0));
 fa:=normal(y0+sl*(lo-x0));fb:=normal(y0+sl*(hi-x0));
 if evalf(fa)<-1e-5 or evalf(fb)<-1e-5 then return "ERR: f<0"; fi;
 return flin(lo,hi,fa,fb);
ffunction:;
