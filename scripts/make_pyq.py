import glob,os,re,shutil,subprocess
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
X=(30,620)
box={
'S25':{"1(a)":b(1,R,378,542),"1(b)":b(1,R,540,622),"1(c)":b(1,R,620,731),"1(d)":b(1,R,725,852),"1(d) OR":b(2,L,93,168),
"2(a)":b(2,L,205,330),"2(b)":b(2,L,328,398),"2(c)(i)":b(2,L,393,472),"2(c)(ii)":b(2,L,473,524),"2(d)":b(2,L,520,635),"2(d) OR":b(2,L,642,742),
"3(a)":b(2,R,143,216),"3(b)":b(2,R,228,292),"3(c)(i)":b(2,R,295,385),"3(c)(ii)":b(2,R,408,482),"3(d)":b(2,R,490,573),"3(d) OR":b(2,R,600,682),
"4(a)":b(2,R,678,765),"4(b)":b(2,R,772,865),"4(c)(i)":b(1,L,78,142),"4(c)(ii)":b(1,L,158,240),"4(d)":b(1,L,245,295),"4(d) OR":b(1,L,338,402)},
'S26':{"1(a)":b(1,X,385,445),"1(b)":b(1,X,455,545),"1(c)":b(1,X,550,612),"1(c) OR":b(1,X,625,692),"2(a)":b(1,X,700,792),"2(b)":b(1,X,786,872),"2(c)":b(1,X,875,920),
"3(a)":b(2,X,53,94),"3(b)":b(2,X,100,142),"3(c)":b(2,X,155,184),"3(c) OR":b(2,X,205,240),"4(a)":b(2,X,275,318),"4(b)":b(2,X,322,362),"4(c)":b(2,X,368,412),"4(c) OR":b(2,X,414,462),
"5(a)":b(2,X,452,514),"5(b)":b(2,X,512,562),"5(c)":b(2,X,575,622),"6(a)":b(2,X,638,696),"6(b)":b(2,X,692,752),"6(c)":b(2,X,748,800),"6(c) OR":b(2,X,808,852)}}
os.makedirs('/tmp/hi',exist_ok=True)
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
sol.update({
('S25','2(a)'):["Here $u=\\tfrac12\\ln(x^2+y^2)$ and $v=\\tan^{-1}(kx/y)$. $f$ is analytic if the partial derivatives are continuous and $u_x=v_y$, $u_y=-v_x$.",T(r"u_x=\frac{x}{x^2+y^2},\qquad v_y=\frac{-kx}{y^2+k^2x^2}"),"**Answer:** $k=-1$ (the second equation then holds too)."],
('S25','2(b)'):["$u=x^3+3x^2y-3xy^2-y^3$. By Milne-Thomson, $f'(z)=u_x-iu_y$ at $y=0$, which is $3z^2-3iz^2$.",T(r"f(z)=(1-i)z^3+C"),T(r"v=-x^3+3x^2y+3xy^2-y^3+c")],
('S25','2(d)'):[T(r"u_r=\tfrac1r v_\theta,\qquad v_r=-\tfrac1r u_\theta"),"With $u=r^2\\cos2\\theta$ and $v=r^2\\sin k\\theta$: $2r\\cos2\\theta=rk\\cos k\\theta$.","**Answer:** $k=2$"],
('S26','4(a)'):["$v=\\cos x\\cosh y$ satisfies $v_{xx}+v_{yy}=0$.",T(r"u_x=v_y=\cos x\sinh y,\quad u_y=-v_x=\sin x\cosh y"),T(r"u=\sin x\sinh y+c"),"**Answer:** $f(z)=\\sin x\\sinh y+i\\cos x\\cosh y+c=i\\cos z+c$"],
('S26','4(c) OR'):["$f$ is analytic exactly when $u_x=v_y$ and $u_y=-v_x$, with continuous partial derivatives.","$2z+3\\bar z=5x-iy$, so $u=5x$, $v=-y$. Then $u_x=5$ but $v_y=-1$ everywhere.","**Answer:** $f$ is nowhere analytic."],
('S25','2(d) OR'):["A **harmonic** function has continuous second derivatives and $g_{xx}+g_{yy}=0$.","$u=x^2-y^2+2x+1$ and $v=2xy+2y$, so $g=u+v$ has $g_{xx}=2$, $g_{yy}=-2$.","**Answer:** yes, $g$ is harmonic."],
('S26','4(c)'):[T(r"u_{xx}+u_{yy}=(6+2b)x+(2a+12)y=0"),"**Answer:** $a=-6$, $b=-3$"],
('S26','5(a)'):["$u_{xx}=-6x$ and $u_{yy}=6x$, so $u$ is harmonic.",T(r"v_y=u_x=2+3y^2-3x^2\Rightarrow v=2y+y^3-3x^2y+h(x)"),"$v_x=-u_y$ gives $h'(x)=0$.","**Answer:** $v=2y+y^3-3x^2y+c$"],
('S25','2(c)(i)'):["Put $z=1/w$, $w=u+iv$: $|1+2iw|=2|w|$.",T(r"(1-2v)^2+4u^2=4u^2+4v^2"),"**Answer:** the straight line $v=\\tfrac14$."],
('S25','2(c)(ii)'):["Put $z=w/3$: $|w/3+1|=2$.","**Answer:** the circle $|w+3|=6$, centre $-3$, radius $6$."],
('S26','4(b)'):["$z=\\dfrac{w}{1+i}$, so $x=\\dfrac{u+v}{2}$ and $y=\\dfrac{v-u}{2}$.","**Answer:** $x>1$ maps to $u+v>2$, and $y<0$ maps to $v<u$.","Draw the lines $u+v=2$ and $v=u$ and shade above the first and below the second."],
('S25','4(d)'):["$z=2+i$ is inside the ellipse, since $\\tfrac49+\\tfrac14<1$. Use the formula for derivatives with $g=3z^2+7z+1$.",T(r"I=\frac{2\pi i}{2!}g''(2+i)=\pi i(6)"),"**Answer:** $6\\pi i$"],
('S25','4(d) OR'):["The poles are $2\\pm2i$. Only $2+2i$ is inside $|z-2-i|=2$.",T(r"I=2\pi i\,\frac{(2+2i)+2}{4i}"),"**Answer:** $\\pi(2+i)$"],
('S26','5(c)'):["The poles $\\pm2$ are outside $|z|=3/2$.","**Answer:** $0$, by the Cauchy integral theorem."],
('S26','6(c) OR'):["Poles $0$ and $-1$ are inside $|z+1|=2$; $3$ is outside.","Residue at $0$ is $-4$, at $-1$ is $3$.","**Answer:** $2\\pi i(-4+3)=-2\\pi i$"],
('S25','4(a)'):["**Residue theorem:** $\\oint_C f\\,dz=2\\pi i\\times$ (sum of residues at the singular points inside $C$).","Only $2i$ is inside. It is a pole of order $2$.",T(r"\text{Res}=\left.\frac{d}{dz}(z+2i)^{-2}\right|_{2i}=-\frac{i}{32}"),"**Answer:** $\\pi/16$"],
('S26','5(b)'):["**Residue theorem:** $\\oint_C f\\,dz=2\\pi i\\sum$ residues inside $C$. Both $-1$ and $3$ are inside.",T(r"\text{Res}_{3}=\tfrac9{16},\qquad \text{Res}_{-1}=\tfrac7{16}"),"**Answer:** $2\\pi i$"],
('S25','4(b)'):["Let $u=z+1$, so $1<|u|<3$.",T(r"f=\frac{1}{u-1}-\frac{3}{u}+\frac{2}{u-3}"),T(r"f=\sum_{n=1}^{\infty}u^{-n}-\frac3u-\frac23\sum_{n=0}^{\infty}\left(\frac u3\right)^n"),"**Answer:** the line above with $u=z+1$."],
('S26','6(a)'):[T(r"f=\frac{1}{z-1}+\frac{1}{2-z}"),"**For $0<|z-2|<1$,** with $t=z-2$:",T(r"f=-\sum_{n=0}^{\infty}(-1)^nt^{\,n-1}"),"**For $|z|>1$** there is a pole at $z=2$, so it splits in two.","$1<|z|<2$:",T(r"f=\sum_{n=1}^{\infty}z^{-n}+\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}}"),"$|z|>2$:",T(r"f=\sum_{n=1}^{\infty}(1-2^{n-1})z^{-n}")],
('S25','4(c)(ii)'):["Types: **removable**, **pole** and **essential**.","**Answer:** $z=3$ is a pole of order $2$; $z=2$ and $z=-2$ are simple poles."],
('S26','6(b)'):["$(z^2+1)(z-i)^2=(z+i)(z-i)^3$.","**Answer:** first function: $z=i$ is a pole of order $3$, $z=-i$ a simple pole. $z\\cos(1/z)$ has an essential singularity at $z=0$."],
('S25','4(c)(i)'):["On $y=x^2$, $dz=(1+2ix)\\,dx$.",T(r"I=\int_0^1(x^2-ix^4)(1+2ix)\,dx"),"**Answer:** $\\dfrac23+\\dfrac{3}{10}i$"],
('S26','6(c)'):["Go along each side: from $0$ to $2$ gives $2$; from $2$ to $2+2i$ gives $4i$; from $2+2i$ back to $0$ gives $-2-2i$.","**Answer:** $2i$"]})

from pyq_data import basic_electronics, engineering_graphics, web_technology, english, egd_drawings

NAMES={'S25':"Summer 2025",'S26':"Summer 2026",'W24':"Winter 2024",'W25':"Winter 2025"}
def paper_file(code,p):
    season={'S':'summer','W':'winter'}[p[0]]
    return f"ref/exam-papers/{season}/{code}-{season}-20{p[1:]}.pdf"
def short(label): return label.replace(' ','').replace('(','').replace(')','')

scans={}
def scan(code,p):
    if (code,p) not in scans:
        out=f'/tmp/hi/{code}-{p}'
        subprocess.run(['pdftoppm','-r','160','-png',paper_file(code,p),out],check=True)
        scans[code,p]=[Image.open(f) for f in sorted(glob.glob(out+'-*.png'))]
    return scans[code,p]

def clean(im):
    """White out slivers of the neighbouring line left at the top or bottom edge."""
    w,h=im.size
    ink=[sum(im.crop((0,y,w,y+1)).histogram()[:160])>1 for y in range(h)]
    for ys in (range(h),range(h-1,-1,-1)):
        run=[]
        for y in ys:
            if not ink[y]: break
            run.append(y)
        if 0<len(run)<=9: im.paste(255,(0,min(run),w,max(run)+1))
    return im

def cut(code,p,boxes,path):
    """Crop the boxes and stack them into one image."""
    parts=[]
    for pg,*c in boxes:
        page=scan(code,p)[pg-1]
        k=page.width/(1308 if page.width>page.height else 827)
        parts.append(clean(page.crop([round(v*k) for v in c]).convert('L')))
    img=Image.new('L',(max(i.width for i in parts),sum(i.height for i in parts)),255)
    y=0
    for i in parts: img.paste(i,(0,y)); y+=i.height
    img.save(path,optimize=True)

# Maths-II uses the 80 dpi boxes above; convert them to the same layout as the other subjects.
def maths_box(p,label):
    pg,*c=box[p][label]
    page=scan('105BS',p)[pg-1]
    k=page.width/(1308 if page.width>page.height else 827)
    return [(pg,*[v*2/k for v in c])]

maths=[(ch,[(t,hard[t],[(p,l,m,maths_box(p,l),"\n\n".join(sol[p,l])) for p,l,m,_ in qs]) for t,qs in topics]) for ch,topics in data]
subjects=[("Mathematics-II","maths-ii","105BS",maths)]+[(m.NAME,m.SLUG,m.CODE,m.CHAPTERS) for m in (basic_electronics,engineering_graphics,web_technology,english)]

shutil.rmtree('src/pages/pyq',ignore_errors=True); shutil.rmtree('static/pyq',ignore_errors=True)
if os.path.exists('src/pages/pyq.md'): os.remove('src/pages/pyq.md')
index=["---","title: PYQ","---","","# Previous year questions","",
       "Open a subject, then a chapter. Topics are listed with the highest score first. Solutions are AI-written, so check them against your notes.",""]
for name,slug,code,chapters in subjects:
    papers=sorted({x[0] for _,ts in chapters for _,_,qs in ts for x in qs},key=lambda p:(p[1:],p[0]))
    have=len(glob.glob(f"ref/exam-papers/*/{code}-*.pdf"))
    assert len(papers)==have,(name,'papers used',len(papers),'of',have)
    N=len(papers); used=", ".join(NAMES[p] for p in papers)
    top=max(sum(x[2] for x in qs) for _,ts in chapters for _,_,qs in ts)
    os.makedirs(f'src/pages/pyq/{slug}'); os.makedirs(f'static/pyq/{slug}')
    index+=[f"## {name}","",f"Papers used: {used}.",""]
    seen=set()
    pages=[]   # (title,url) of this subject's chapters, for the Previous/Next buttons
    for ch,_ in chapters:
        num,title=ch.split('. ',1)
        pages.append((ch,f"/pyq/{slug}/{num}-"+re.sub('[^a-z0-9]+','-',title.lower()).strip('-')))
    for i,(ch,topics) in enumerate(chapters):
        num,title=ch.split('. ',1)
        cslug=num+'-'+re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
        rows=[]
        for t,h,qs in topics:
            n=len(qs); m=sum(x[2] for x in qs); k=len({x[0] for x in qs})
            rep=min(10,1+round(3*(k-1)/(N-1))+n+1); mk=max(1,round(10*m/top))
            rows.append((round((rep+h+mk)/3,1),t,h,qs,n,m,k,rep,mk))
        rows.sort(key=lambda r:-r[0])
        o=["---",f"title: \"PYQ: {title}\"","---","","[All PYQ subjects](/pyq)","",f"# {name}: {ch}","",
           f"Scores use these papers: {used}. Hardness is an AI estimate. Marks include both sides of an OR choice.",""]
        if N<=2: o+=[":::caution",f"Only {N} papers so far, so treat the scores as a rough guide.",":::",""]
        for score,t,h,qs,n,m,k,rep,mk in rows:
            o+=[f"## {t}","",f"**Asked {n} {'time' if n==1 else 'times'}, in {k} of {N} papers. Topic score: {score}/10**","",
                "| Repeats | Hardness | Marks |","|---|---|---|",f"| {rep}/10 | {h}/10 | {mk}/10 ({m} marks) |",""]
            for p,label,marks,boxes,answer in sorted(qs,key=lambda x:(x[0][1:],x[0])):
                file=f"{p}-{short(label)}.png"
                assert file.lower() not in seen,(name,file); seen.add(file.lower())
                cut(code,p,boxes,f'static/pyq/{slug}/{file}')
                if slug=='engineering-graphics' and (p,short(label)) in egd_drawings.DRAWINGS:
                    egd_drawings.draw((p,short(label)),f'static/pyq/{slug}/sol-{file}')
                    note=" Drawn to 1:5." if (p,short(label))==('S26','1c') else " Check sizes against the steps; the picture is not to scale."
                    answer+=f"\n\n![Solution drawing](pathname:///pyq/{slug}/sol-{file})\n\n*{note.strip()}*"
                o+=[f"### {NAMES[p]}, Q{label} ({marks} {'mark' if marks==1 else 'marks'})","",
                    f"![{NAMES[p]} question {label}](pathname:///pyq/{slug}/{file})","",
                    "<details>","<summary>Show solution</summary>","",answer,"","</details>",""]
        o+=["import PaginatorNavLink from '@theme/PaginatorNavLink';","",
            f'<nav className="pagination-nav" aria-label="{name} chapters">']
        for j,label,nxt in ((i-1,'Previous','false'),(i+1,'Next','true')):
            if 0<=j<len(pages):
                t,u=pages[j]
                o.append(f'<PaginatorNavLink subLabel="{label}" title="{t}" permalink="{u}" isNext={{{nxt}}} />')
        o+=["</nav>",""]
        open(f'src/pages/pyq/{slug}/{cslug}.md','w').write("\n".join(o))
        count=sum(len(qs) for _,_,qs in topics)
        index.append(f"- [{ch}](/pyq/{slug}/{cslug}): {len(topics)} {'topic' if len(topics)==1 else 'topics'}, {count} {'question' if count==1 else 'questions'}")
    index.append("")
    print(name,N,'papers',len(seen),'questions')
open('src/pages/pyq/index.md','w').write("\n".join(index))
