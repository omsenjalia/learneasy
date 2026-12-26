import glob,os,shutil,subprocess
from PIL import Image
M=lambda r:r"$$\begin{bmatrix}"+r+r"\end{bmatrix}$$"
# (chapter,[(topic,[(paper,q,marks,text)])])
S,W='S25','S26'
data=[
("1. Matrices",[
("Eigenvalues, eigenvectors and diagonalisation",[
(S,"1(c)",4,"Find an eigenvector for the smallest eigenvalue of:\n\n"+M(r"4&2&-2\\-5&3&2\\-2&4&1")),
(W,"1(a)",4,"Find an eigenvector for the largest eigenvalue of:\n\n"+M(r"0&1&1\\1&0&1\\1&1&0")),
(S,"1(d) OR",3,"Find the algebraic and geometric multiplicity of the largest eigenvalue of:\n\n"+M(r"1&-2\\-5&4")),
(W,"2(b)",4,"Check whether this matrix is diagonalisable. If yes, write the diagonal matrix.\n\n"+M(r"1&-6&-4\\0&4&2\\0&-6&-3"))]),
("Systems of linear equations",[
(S,"1(b)",4,r"Find $\lambda$ so there is a unique solution:"+"\n\n$$2x-y+3z=3$$\n\n$$4x+2y-2z=2$$\n\n$$6x-3y+\\lambda z=9$$"),
(W,"1(b)",3,r"Find $\mu$ so the system is inconsistent:"+"\n\n$$x+2y+z=3$$\n\n$$2x+5y+3z=8$$\n\n$$3x+8y+(\\mu+1)z=14$$"),
(W,"1(c) OR",3,"Solve:\n\n$$x+y-3z=0$$\n\n$$4x-2y+6z=0$$\n\n$$15x-3y+9z=0$$")]),
("Inverse by Gauss-Jordan",[
(S,"1(d)",3,"Find the inverse by the Gauss method:\n\n"+M(r"2&6&6\\2&7&6\\2&7&7")),
(W,"1(c)",3,"Find the inverse by the Gauss-Jordan method:\n\n"+M(r"1&2&3\\2&5&3\\1&0&8"))]),
("Echelon form and rank",[
(S,"1(a)",4,"Reduce to reduced row echelon form. Find the rank and nullity.\n\n"+M(r"2&-1&3&3\\-4&-2&2&-2\\6&-3&1&9\\6&1&1&5")),
(W,"2(a)",2,"Which of these are in row echelon form, and which in reduced row echelon form?\n\n"+M(r"1&0&0&0\\0&1&2&0\\0&0&0&1")+"\n\n"+M(r"1&0&0&0&1\\0&1&0&0&2\\0&0&0&0&1"))])]),
("2. Differential equations",[
("Variation of parameters",[
(S,"3(a)",4,r"Solve by variation of parameters: $y''+y=\sec^3x$"),
(W,"2(c)",4,r"Solve by variation of parameters: $y''-5y'+6y=e^{3x}\cos x$")]),
("Series solution",[
(S,"3(b)",4,r"Solve $y''+xy=0$ by series about the ordinary point $x=0$."),
(W,"3(a)",4,r"Find the power series solution of $y''=y'$ about $x=0$.")]),
("Ordinary and singular points",[
(S,"3(d)",3,r"Find the regular singular points: $(x^2-1)(x^2+4)y''+(x+1)y'+2(x^2+4)y=0$"),
(W,"3(b)",3,r"Classify ordinary, regular and irregular singular points: $(x-1)y''+xy'+\frac{1}{x}y=0$")]),
("Cauchy-Euler equations",[
(S,"3(c)(i)",2,r"Find the complementary function: $\frac{d}{dx}\left(x^2\frac{dy}{dx}\right)-2y=0$"),
(S,"3(d) OR",3,r"Solve: $x^2y''+xy'+4y=10$"),
(W,"3(c)",3,r"Identify and solve: $x^2y''-3xy'+4y=0$")]),
("Constant coefficients with starting values",[
(S,"3(c)(ii)",2,r"Solve $y''-7y'+6y=0$, with $y(0)=1$, $y'(0)=0$."),
(W,"3(c) OR",3,r"Solve $y''+2y'+2y=0$, with $y(0)=1$, $y(\pi/2)=0$.")])]),
("3. Complex differentiation",[
("Analytic functions and Cauchy-Riemann",[
(S,"2(a)",4,r"State the conditions for $f(z)=u+iv$ to be analytic. Find $k$ so that $f(z)=\frac12\ln(x^2+y^2)+i\tan^{-1}\left(\frac{kx}{y}\right)$ is analytic."),
(S,"2(b)",4,r"Find the analytic function and $v$, given $u=(x-y)(x^2+y^2+4xy)$."),
(S,"2(d)",3,r"Write the polar Cauchy-Riemann equations. Find $k$ so that $f(z)=r^2(\cos2\theta+i\sin k\theta)$ is analytic."),
(W,"4(a)",4,r"Find the analytic function $f(z)=u+iv$ if $v=\cos x\cosh y$."),
(W,"4(c) OR",3,r"State the necessary and sufficient condition for analyticity. Show that $f(z)=2z+3\bar z$ is nowhere analytic.")]),
("Harmonic functions",[
(S,"2(d) OR",3,r"Define a harmonic function. For $u+iv=z^2+2z+1$, is $g=u+v$ harmonic?"),
(W,"4(c)",3,r"$u=x^3+ax^2y+bxy^2+2y^3$ is harmonic. Find $a$ and $b$."),
(W,"5(a)",4,r"Show that $u=2x+3xy^2-x^3$ is harmonic. Find its harmonic conjugate.")]),
("Mappings (transformations)",[
(S,"2(c)(i)",2,r"Find the image of $|z+2i|=2$ under $w=1/z$."),
(S,"2(c)(ii)",2,r"Find the image of $|z+1|=2$ under $w=3z$."),
(W,"4(b)",3,r"Find and draw the image of the half planes $x>1$ and $y<0$ under $w=(1+i)z$.")])]),
("4. Complex integration",[
("Cauchy integral theorem and formula",[
(S,"4(d)",3,r"Evaluate $\int_C\frac{3z^2+7z+1}{(z-2-i)^3}dz$, $C$: $4x^2+9y^2=36$."),
(S,"4(d) OR",3,r"Evaluate $\oint_C\frac{z+2}{z^2-4z+8}dz$, $C$: $|z-2-i|=2$."),
(W,"5(c)",2,r"Evaluate $\oint_C\frac{z^2}{z^2-4}dz$, $C$: $|z|=3/2$. State the result used."),
(W,"6(c) OR",3,r"Use the Cauchy integral formula: $\oint_C\frac{12}{z(z+1)(z-3)}dz$, $C$: $|z+1|=2$.")]),
("Residue theorem",[
(S,"4(a)",4,r"State the residue theorem. Evaluate $\oint_C\frac{dz}{(z^2+4)^2}$, $C$: $|z-i|=2$."),
(W,"5(b)",4,r"State the residue theorem. Evaluate $\oint_C\frac{z^2}{(z+1)^2(z-3)}dz$, $C$: $|z-1|=3$.")]),
("Laurent series",[
(S,"4(b)",4,r"Expand $f(z)=\frac{7z-2}{z(z+1)(z-2)}$ in $1<|z+1|<3$."),
(W,"6(a)",4,r"Expand $f(z)=\frac{1}{(z-1)(2-z)}$ for $0<|z-2|<1$ and for $|z|>1$.")]),
("Types of singularities",[
(S,"4(c)(ii)",2,r"Name the types of singularity. Classify those of $\frac{5}{(z-3)^2(z^2-4)}$."),
(W,"6(b)",3,r"Classify the singularities of $\frac{z-1}{(z^2+1)(z-i)^2}$ and $z\cos(1/z)$.")]),
("Line integrals",[
(S,"4(c)(i)",2,r"Evaluate $\int_C(x^2-iy^2)dz$ along $y=x^2$ from $(0,0)$ to $(1,1)$."),
(W,"6(c)",3,r"Find $\oint_C\mathrm{Re}(z)\,dz$ around the triangle $0, 2, 2+2i$, anticlockwise.")])])]

# boxes on the 80 dpi page: (page,left,top,right,bottom)
L,R=(60,625),(700,1275)
def b(p,x,t,bt): return (p,x[0],t,x[1],bt)
X=(45,620)
box={
'S25':{"1(a)":b(1,R,378,542),"1(b)":b(1,R,540,622),"1(c)":b(1,R,620,718),"1(d)":b(1,R,725,852),"1(d) OR":b(2,L,93,160),
"2(a)":b(2,L,205,330),"2(b)":b(2,L,328,398),"2(c)(i)":b(2,L,393,472),"2(c)(ii)":b(2,L,472,518),"2(d)":b(2,L,520,635),"2(d) OR":b(2,L,642,742),
"3(a)":b(2,R,142,202),"3(b)":b(2,R,228,288),"3(c)(i)":b(2,R,295,385),"3(c)(ii)":b(2,R,405,472),"3(d)":b(2,R,488,552),"3(d) OR":b(2,R,595,668),
"4(a)":b(2,R,678,765),"4(b)":b(2,R,772,865),"4(c)(i)":b(1,L,78,142),"4(c)(ii)":b(1,L,158,240),"4(d)":b(1,L,245,295),"4(d) OR":b(1,L,338,402)},
'S26':{"1(a)":b(1,X,385,445),"1(b)":b(1,X,455,545),"1(c)":b(1,X,550,612),"1(c) OR":b(1,X,625,692),"2(a)":b(1,X,700,792),"2(b)":b(1,X,786,872),"2(c)":b(1,X,875,920),
"3(a)":b(2,X,53,94),"3(b)":b(2,X,100,142),"3(c)":b(2,X,155,184),"3(c) OR":b(2,X,205,240),"4(a)":b(2,X,275,318),"4(b)":b(2,X,322,362),"4(c)":b(2,X,368,412),"4(c) OR":b(2,X,414,462),
"5(a)":b(2,X,452,514),"5(b)":b(2,X,512,562),"5(c)":b(2,X,575,622),"6(a)":b(2,X,638,696),"6(b)":b(2,X,692,752),"6(c)":b(2,X,748,800),"6(c) OR":b(2,X,808,852)}}
os.makedirs('static/pyq/maths-ii',exist_ok=True); os.makedirs('/tmp/hi',exist_ok=True)
pages={}
for y,k in (('2025','S25'),('2026','S26')):
    subprocess.run(['pdftoppm','-r','160','-png',f'ref/exam-papers/summer/105BS-summer-{y}.pdf',f'/tmp/hi/{y}'],check=True)
    pages[k]=[Image.open(f'/tmp/hi/{y}-{i}.png') for i in (1,2)]
def img(p,q):
    pg,*c=box[p][q]; name=f"{p}-{q.replace(' ','').replace('(','').replace(')','')}.png"
    pages[p][pg-1].crop([v*2 for v in c]).convert('L').save('static/pyq/maths-ii/'+name,optimize=True)
    return name
def T(x): return f"$${x}$$"
def B(r): return r"\begin{bmatrix}"+r+r"\end{bmatrix}"
sol={
('S25','1(c)'):["Solve $\\det(A-\\lambda I)=0$. The eigenvalues are $1,2,5$, so the smallest is $1$.","Solve $(A-I)v=0$:",T("3x+2y-2z=0"),T("-2x+4y=0"),"So $x=2y$ and $z=4y$.","**Answer:** $v=(2,1,4)^T$"],
('S26','1(a)'):["The eigenvalues are $2,-1,-1$, so the largest is $2$.","$(A-2I)v=0$ gives $x=y=z$.","**Answer:** $v=(1,1,1)^T$"],
('S25','1(d) OR'):[T(r"\lambda^2-5\lambda-6=0\Rightarrow\lambda=6,\,-1"),"The largest is $6$. It appears once, and $A-6I$ has rank $1$.","**Answer:** algebraic multiplicity $1$, geometric multiplicity $1$."],
('S26','2(b)'):["The eigenvalues are $1,1,0$.","For $\\lambda=1$, $A-I$ has rank $1$, so there are $2$ independent eigenvectors: $(1,0,0)^T$ and $(0,-2,3)^T$.","For $\\lambda=0$: $(-2,1,-2)^T$.","**Answer:** diagonalisable.",T("D="+B(r"1&0&0\\0&1&0\\0&0&0"))],
('S25','1(b)'):["A unique solution needs a non-zero determinant.",T(r"\det=8(\lambda-9)"),"**Answer:** any $\\lambda\\neq 9$."],
('S26','1(b)'):["$R_2-2R_1$ gives $y+z=2$.","$R_3-3R_1$ gives $2y+(\\mu-2)z=5$.","Subtract twice the first from the second:",T(r"(\mu-4)z=1"),"**Answer:** $\\mu=4$ (it becomes $0=1$)."],
('S26','1(c) OR'):["The determinant is $0$, so there are infinitely many solutions.","$2E_1+E_2$ gives $6x=0$. Then $E_1$ gives $y=3z$.","**Answer:** $(x,y,z)=t(0,3,1)$"],
('S25','1(d)'):["Start with $[A\\,|\\,I]$. Apply $R_3-R_2$, then $R_2-R_1$.","Then $R_1-6R_2-6R_3$, and divide $R_1$ by $2$.",T("A^{-1}="+B(r"7/2&0&-3\\-1&1&0\\0&-1&1"))],
('S26','1(c)'):["Start with $[A\\,|\\,I]$. Apply $R_2-2R_1$ and $R_3-R_1$, then $R_3+2R_2$.","Make the third pivot $1$, then clear above the pivots.",T("A^{-1}="+B(r"-40&16&9\\13&-5&-3\\5&-2&-1"))],
('S25','1(a)'):["RREF","**Answer:** rank and nullity are below."],
('S26','2(a)'):["Matrix (1): every pivot is the only non-zero entry in its column. It is in **both** forms.","Matrix (2): the last pivot column also has $1$ and $2$ above it. It is in **row echelon form only**."],
('S25','3(a)'):["Complementary part: $c_1\\cos x+c_2\\sin x$, Wronskian $1$.",T(r"u_1'=-\tan x\sec^2x,\quad u_2'=\sec^2x"),T(r"u_1=-\tfrac12\tan^2x,\quad u_2=\tan x"),T(r"y=c_1\cos x+c_2\sin x+\tfrac12\sin x\tan x")],
('S26','2(c)'):["Complementary part: $c_1e^{2x}+c_2e^{3x}$, Wronskian $e^{5x}$.",T(r"u_1'=-e^x\cos x,\quad u_2'=\cos x"),T(r"u_1=-\tfrac12e^x(\cos x+\sin x),\quad u_2=\sin x"),T(r"y=c_1e^{2x}+c_2e^{3x}+\tfrac12e^{3x}(\sin x-\cos x)")],
('S25','3(b)'):["Put $y=\\sum a_nx^n$.",T(r"a_2=0,\quad a_{n+2}=-\frac{a_{n-1}}{(n+2)(n+1)}"),T(r"y=a_0\left(1-\frac{x^3}{6}+\frac{x^6}{180}-\cdots\right)"),T(r"\quad+a_1\left(x-\frac{x^4}{12}+\frac{x^7}{504}-\cdots\right)")],
('S26','3(a)'):["Put $y=\\sum a_nx^n$.",T(r"a_{n+2}=\frac{a_{n+1}}{n+2}"),T(r"y=a_0+a_1\left(x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\right)"),"This is $c_1+c_2e^x$."],
('S25','3(d)'):["Singular points: $x=\\pm1,\\ \\pm2i$.","At each one, $(x-x_0)P$ and $(x-x_0)^2Q$ stay finite.","**Answer:** all four are regular singular points."],
('S26','3(b)'):[T(r"P=\frac{x}{x-1},\quad Q=\frac{1}{x(x-1)}"),"**Answer:** $x=0$ and $x=1$ are regular singular. All other points are ordinary. None are irregular."],
('S25','3(c)(i)'):["Expand: $x^2y''+2xy'-2y=0$. Try $y=x^m$: $m^2+m-2=0$, so $m=1,-2$.",T(r"y_c=c_1x+\frac{c_2}{x^2}")],
('S25','3(d) OR'):["Try $y=x^m$: $m^2+4=0$. The particular part is $10/4$.",T(r"y=c_1\cos(2\ln x)+c_2\sin(2\ln x)+\tfrac52")],
('S26','3(c)'):["It is Cauchy-Euler. $m^2-4m+4=0$, so $m=2,2$.",T(r"y=(c_1+c_2\ln x)\,x^2")],
('S25','3(c)(ii)'):["$m=1,6$. The conditions give $c_1+c_2=1$ and $c_1+6c_2=0$.",T(r"y=\tfrac65e^x-\tfrac15e^{6x}")],
('S26','3(c) OR'):["$m=-1\\pm i$, so $y=e^{-x}(c_1\\cos x+c_2\\sin x)$. The conditions give $c_1=1,\\ c_2=0$.",T(r"y=e^{-x}\cos x")]}
import sympy as sp
A=sp.Matrix([[2,-1,3,3],[-4,-2,2,-2],[6,-3,1,9],[6,1,1,5]]); rr=A.rref()[0]; rk=A.rank()
sol[('S25','1(a)')]=["Use row operations to make each pivot $1$ and clear the rest of its column.",T(r"\text{RREF}="+sp.latex(rr)),f"**Answer:** rank $={rk}$, nullity $={4-rk}$."]
assert sp.Matrix([[2,6,6],[2,7,6],[2,7,7]]).inv()==sp.Matrix([[sp.Rational(7,2),0,-3],[-1,1,0],[0,-1,1]])
assert sp.Matrix([[1,2,3],[2,5,3],[1,0,8]]).inv()==sp.Matrix([[-40,16,9],[13,-5,-3],[5,-2,-1]])
hard={"Eigenvalues, eigenvectors and diagonalisation":7,"Systems of linear equations":4,"Inverse by Gauss-Jordan":4,"Echelon form and rank":4,"Variation of parameters":8,"Series solution":8,"Ordinary and singular points":5,"Cauchy-Euler equations":5,"Constant coefficients with starting values":3,"Analytic functions and Cauchy-Riemann":6,"Harmonic functions":5,"Mappings (transformations)":7,"Cauchy integral theorem and formula":6,"Residue theorem":8,"Laurent series":8,"Types of singularities":4,"Line integrals":5}
names={'S25':"Summer 2025",'S26':"Summer 2026"}
top=max(sum(q[2] for q in qs) for _,ts in data for _,qs in ts)
shutil.rmtree('src/pages/pyq',ignore_errors=True); os.makedirs('src/pages/pyq/maths-ii')
if os.path.exists('src/pages/pyq.md'): os.remove('src/pages/pyq.md')
index=[]
for ch,topics in data:
    slug=ch.split('. ')[0]+'-'+ch.split('. ')[1].lower().replace(' ','-')
    o=["---",f"title: \"PYQ: {ch[3:]}\"","---","",f"[All PYQ chapters](/pyq)","",f"# Maths-II: {ch}","","Scores use only the Summer 2025 and 2026 papers. Hardness is an AI estimate.",""]
    rows=[]
    for t,qs in topics:
        n=len(qs); m=sum(q[2] for q in qs); both=len({q[0] for q in qs})
        rep=min(10,(4 if both==2 else 1)+n+1); mk=max(1,round(10*m/top)); h=hard[t]
        rows.append((round((rep+h+mk)/3,1),t,qs,n,m,both,rep,h,mk))
    rows.sort(key=lambda r:(-r[6],-r[8]))
    for sc,t,qs,n,m,both,rep,h,mk in rows:
        o+=[f"## {t}","",f"**Asked {n} times, in {both} of 2 papers. Topic score: {sc}/10**","",f"| Repeats | Hardness | Marks |","|---|---|---|",f"| {rep}/10 | {h}/10 | {mk}/10 ({m} marks) |",""]
        for p,q,marks,text in qs:
            o+=[f"### {names[p]}, Q{q} ({marks} marks)","",f"![{names[p]} question {q}](pathname:///pyq/maths-ii/{img(p,q)})",""]
            s=sol.get((p,q))
            o+=(["<details>","<summary>Show solution</summary>",""]+sum([[x,""] for x in s],[])+["</details>",""]) if s else ["*Solution not added yet.*",""]
    open(f'src/pages/pyq/maths-ii/{slug}.md','w').write("\n".join(o))
    index.append(f"- [{ch}](/pyq/maths-ii/{slug}): {len(topics)} topics")
o=["---","title: PYQ","---","","# Previous year questions","","## Maths-II",""]+index+["","## Other subjects","","Not sorted by chapter yet. Open the papers below.",""]
for code,name in [("113ES","Basic Electronics"),("102ES","Engineering Graphics"),("112SB","Web Technology"),("101HS","English")]:
    o+=[f"### {name}",""]
    for f in sorted(glob.glob(f"static/papers/{code}-*.pdf"),key=lambda f:f[-8:-4],reverse=True):
        _,s,y=os.path.basename(f)[:-4].split('-'); o.append(f"- [{s.title()} {y}](pathname:///papers/{os.path.basename(f)})")
    o.append("")
open('src/pages/pyq/index.md','w').write("\n".join(o))
