// PARTIDA Y ENVOLVENTE XCAS (CASIO FX-CG50 <2.5KB)
// spart([[k*x,0,2],[k*(4-x),2,4]]) -> Rechazo partida + K + M + EF
// senv(f,a,b,Mx) -> Eficiencia con cota M o envolvente M(x)

function pmax(fx,xv,lo,hi)
  local df,cr,j,pt,bm,bx,val,bn,lon,hin,tf,ti;
  tf:=type(1.0); ti:=type(1); lon:=evalf(lo); hin:=evalf(hi);
  bx:=lo; bm:=normal(subst(fx,xv,lo)); bn:=evalf(re(bm));
  val:=normal(subst(fx,xv,hi));
  if evalf(re(val))>bn then bx:=hi; bm:=val; bn:=evalf(re(val)); fi;
  df:=normal(diff(fx,xv));
  if df!=0 then
    cr:=solve(df=0,xv);
    if type(cr)==type([]) then
      for j from 0 to size(cr)-1 do
        pt:=cr[j];
        if has(pt,xv)==0 and abs(evalf(im(pt)))<0.00001 and (type(evalf(re(pt)))==tf or type(evalf(re(pt)))==ti) then
          if evalf(re(pt))>lon+0.00001 and evalf(re(pt))<hin-0.00001 then
            val:=normal(subst(fx,xv,pt));
            if evalf(re(val))>bn then bx:=pt; bm:=val; bn:=evalf(re(val)); fi;
          fi;
        fi;
      od;
    fi;
  fi;
  return [bx,bm];
ffunction:;

function spart(tr)
  local sy,xv,tv,nt,uk,lns,j,jj,ar,ks,kv,lo,hi,nt2,fp,ai,bi,mx,xm,mv,bn,ef,out;
  sy:=expr("[x,R1,R2,MET,RECH_P,DOM,K,TR,xM,EF,x1,y1]");
  xv:=sy[0]; tv:=expr("tt9"); nt:=size(tr); uk:=0; ar:=0;
  lo:=tr[0][1]; hi:=tr[0][2];
  for j from 0 to nt-1 do
    fp:=tr[j][0]; ai:=tr[j][1]; bi:=tr[j][2];
    if uk==0 then
      lns:=lname(fp);
      for jj from 0 to size(lns)-1 do if lns[jj]!=xv then uk:=lns[jj]; break; fi; od;
    fi;
    if evalf(ai)<evalf(lo) then lo:=ai; fi;
    if evalf(bi)>evalf(hi) then hi:=bi; fi;
    ar:=ar+integrate(subst(fp,xv,tv),tv,ai,bi);
  od;
  kv:=0;
  if uk!=0 then
    ks:=solve(ar=1,uk);
    if type(ks)!=type([]) or size(ks)==0 then return "ERR: sin K"; fi;
    kv:=ks[0];
    for j from 0 to size(ks)-1 do if abs(evalf(im(ks[j])))<0.00001 and evalf(re(ks[j]))>0 then kv:=ks[j]; break; fi; od;
  fi;
  nt2:=[]; xm:=lo; mv:=0; bn:=-1;
  for j from 0 to nt-1 do
    fp:=tr[j][0]; ai:=tr[j][1]; bi:=tr[j][2];
    if uk!=0 then fp:=normal(subst(fp,uk,kv)); fi;
    nt2:=append(nt2,[fp,ai,bi]);
    mx:=pmax(fp,xv,ai,bi);
    if evalf(re(mx[1]))>bn then xm:=mx[0]; mv:=mx[1]; bn:=evalf(re(mv)); fi;
  od;
  ef:=normal(1/(mv*(hi-lo)));
  out:=[[sy[3],sy[4]],[sy[5],[lo,hi]]];
  if uk!=0 then out:=append(out,[sy[6],uk=kv]); fi;
  return concat(out,[[sy[7],nt2],[sy[8],[xm,mv]],[sy[9],[ef,evalf(100*ef,4)]],[sy[10],lo+normal(hi-lo)*sy[1]],[sy[11],mv*sy[2]]]);
ffunction:;

function senv(fe,lo,hi,mx)
  local sy,xv,tv,ar,ef;
  sy:=expr("[x,AREA_M,EF,gx_ENV]");
  xv:=sy[0]; tv:=expr("tt9");
  ar:=normal(integrate(subst(mx,xv,tv),tv,lo,hi));
  ef:=normal(1/ar);
  return [[sy[1],ar],[sy[2],[ef,evalf(100*ef,4)]],[sy[3],normal(mx/ar)]];
ffunction:;
