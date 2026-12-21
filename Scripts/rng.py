// PSEUDOALEATORIOS XCAS (CASIO FX-CG50 <1.5KB)
// scong(x0,a,c,m,n) -> Congruencial (c=0 mult, a=1 adit)
// scmed(x0,n,d)     -> Cuadrados medios (d=0 autodetecta par)

function scong(x0,aa,cc,mm,nn=8)
  local sy,out,xi,xs,j;
  sy:=expr("[i,Xi,Xsig,Ri]");
  out:=[sy]; xi:=x0;
  for j from 0 to nn-1 do
    xs:=irem(aa*xi+cc,mm);
    out:=append(out,[j,xi,xs,evalf(xs/mm,4)]);
    xi:=xs;
  od;
  return out;
ffunction:;

function scmed(x0,nn=8,dd=0)
  local sy,out,xi,sq,xs,j,p1,p2;
  sy:=expr("[i,Xi,Xi2,Xsig,Ri]");
  if dd==0 then dd:=2; while 10^dd<=x0 do dd:=dd+2; od; fi;
  if irem(dd,2)!=0 then return "ERR: d par"; fi;
  p1:=10^(dd/2); p2:=10^dd; out:=[sy]; xi:=x0;
  for j from 0 to nn-1 do
    sq:=xi^2; xs:=irem(iquo(sq,p1),p2);
    out:=append(out,[j,xi,sq,xs,evalf(xs/p2,4)]);
    xi:=xs;
  od;
  return out;
ffunction:;
