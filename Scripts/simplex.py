// SIMPLEX NATIVO XCAS (ULTRA LIVIANO PARA CASIO FX-CG50)
// A:=[[6,16,48000],[12,6,42000],[9,9,36000]]
// simplex(tipo,Z,A,signos,paso)
//  tipo: 1 (MAX), -1 (MIN)
//  Z: [4,3]
//  signos: -1(<=), 0(=), 1(>=)
//  paso: 0 (optima), 1,2,3.. (ver Tabla 1, 2, 3..)
// Ej:
//  simplex(1,[4,3],A,[-1,-1,-1])
//  simplex(1,[4,3],A,[-1,-1,-1],1)

function simplex(tp,c,A,sg=-1,ps=0)
  local sy,mv,m,n,s,ii,jj,fila,art,nom,acol,cj0,cjr,bas,cbv,mat,nt,it,zf,ent,v1,vb,sal,th,tmin,q,piv,out,v,t_in,t_out,t_piv,is_art;
  sy:=expr("[M,cj,ck,xk,B,ba,Z,OPT,FIN,T1,T2,T3,T4,T5,T6,x1,x2,x3,x4,x5,x6,x7,x8,A1,A2,A3,A4,A5,A6,A7,A8,NO_AC,INCOMP]");
  mv:=sy[0];
  m:=size(A);
  n:=size(c);
  if size(A[0])-1!=n then
    return "ERROR: c tiene " + string(n) + " variables pero A tiene " + string(size(A[0])-1);
  fi;
  if type(sg)==type([]) and size(sg)!=m then
    return "ERROR: signos tiene " + string(size(sg)) + " elem pero A tiene " + string(m) + " filas";
  fi;
  s:=[];
  for ii from 0 to m-1 do
    if type(sg)==type([]) then
      s:=append(s,sg[ii]);
    else
      s:=append(s,sg);
    fi;
  od;
  if tp==1 or tp=="max" then
    art:=-mv;
    tp:=1;
  else
    art:=mv;
    tp:=-1;
  fi;
  mat:=[];
  for ii from 0 to m-1 do
    fila:=[A[ii][n]];
    for jj from 0 to n-1 do
      fila:=append(fila,A[ii][jj]);
    od;
    if fila[0]<0 then
      for jj from 0 to n do
        fila[jj]:=-fila[jj];
      od;
      s[ii]:=-s[ii];
    fi;
    mat:=append(mat,fila);
  od;
  nom:=[];
  acol:=[];
  cj0:=[0];
  cjr:=[];
  for jj from 0 to n-1 do
    nom:=append(nom,sy[15+jj]);
    acol:=append(acol,sy[23+jj]);
    cj0:=append(cj0,c[jj]);
    cjr:=append(cjr,c[jj]);
  od;
  bas:=[];
  cbv:=[];
  is_art:=[];
  for ii from 0 to m-1 do
    if s[ii]==-1 or s[ii]=="<=" then
      nt:=size(nom);
      nom:=append(nom,sy[15+nt]);
      acol:=append(acol,sy[23+nt]);
      cj0:=append(cj0,0);
      cjr:=append(cjr,0);
      for jj from 0 to m-1 do
        v:=0;
        if ii==jj then v:=1; fi;
        mat[jj]:=append(mat[jj],v);
      od;
      bas:=append(bas,nom[nt]);
      cbv:=append(cbv,0);
      is_art:=append(is_art,0);
    else
      if s[ii]==1 or s[ii]==">=" then
        nt:=size(nom);
        nom:=append(nom,sy[15+nt]);
        acol:=append(acol,sy[23+nt]);
        cj0:=append(cj0,0);
        cjr:=append(cjr,0);
        for jj from 0 to m-1 do
          v:=0;
          if ii==jj then v:=-1; fi;
          mat[jj]:=append(mat[jj],v);
        od;
      fi;
      nt:=size(nom);
      nom:=append(nom,sy[15+nt]);
      acol:=append(acol,sy[23+nt]);
      cj0:=append(cj0,art);
      cjr:=append(cjr,art);
      for jj from 0 to m-1 do
        v:=0;
        if ii==jj then v:=1; fi;
        mat[jj]:=append(mat[jj],v);
      od;
      bas:=append(bas,nom[nt]);
      cbv:=append(cbv,art);
      is_art:=append(is_art,1);
    fi;
  od;
  nt:=size(nom);
  for it from 1 to 15 do
    zf:=[];
    for jj from 0 to nt do
      v:=0;
      for ii from 0 to m-1 do
        v:=v+cbv[ii]*mat[ii][jj];
      od;
      zf:=append(zf,normal(v-cj0[jj]));
    od;
    ent:=-1;
    vb:=0;
    for jj from 1 to nt do
      if member(nom[jj-1],bas)==0 then
        v1:=subst(zf[jj],mv,100000000);
        if (tp==1 and v1<0) or (tp==-1 and v1>0) then
          if ent==-1 or tp*(v1-vb)<0 then
            ent:=jj;
            vb:=v1;
          fi;
        fi;
      fi;
    od;
    sal:=-1;
    th:=[];
    tmin:=0;
    if ent!=-1 then
      for ii from 0 to m-1 do
        if mat[ii][ent]>0 then
          q:=normal(mat[ii][0]/mat[ii][ent]);
          th:=append(th,q);
          if sal==-1 or q<tmin then
            tmin:=q;
            sal:=ii;
          fi;
        else
          th:=append(th,0);
        fi;
      od;
    else
      for ii from 0 to m-1 do
        th:=append(th,0);
      od;
    fi;
    if ent==-1 then
      t_in:=sy[7];
      t_out:=sy[8];
      t_piv:=sy[8];
      for ii from 0 to m-1 do
        if is_art[ii]==1 and mat[ii][0]>0 then
          t_in:=sy[32];
          t_out:=sy[32];
          t_piv:=sy[32];
        fi;
      od;
      break;
    fi;
    if sal==-1 then
      t_in:=sy[31];
      t_out:=sy[31];
      t_piv:=sy[31];
      break;
    fi;
    piv:=mat[sal][ent];
    t_in:=nom[ent-1];
    t_out:=bas[sal];
    t_piv:=piv;
    if ps==it then
      break;
    fi;
    fila:=[];
    for jj from 0 to nt do
      fila:=append(fila,normal(mat[sal][jj]/piv));
    od;
    mat[sal]:=fila;
    for ii from 0 to m-1 do
      v:=mat[ii][ent];
      if ii!=sal and v!=0 then
        fila:=[];
        for jj from 0 to nt do
          fila:=append(fila,normal(mat[ii][jj]-v*mat[sal][jj]));
        od;
        mat[ii]:=fila;
      fi;
    od;
    bas[sal]:=nom[ent-1];
    cbv[sal]:=cj0[ent];
    is_art[sal]:=0;
  od;
  out:=[
    concat([sy[8+it],sy[1],0],concat(cjr,[t_in])),
    concat([sy[2],sy[3],sy[4]],concat(acol,[sy[5]]))
  ];
  for ii from 0 to m-1 do
    out:=append(out,concat([cbv[ii],bas[ii]],concat(mat[ii],[th[ii]])));
  od;
  out:=append(out,concat([t_out,sy[6]],concat(zf,[t_piv])));
  return out;
ffunction:;
