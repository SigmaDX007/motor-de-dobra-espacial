"""Benchmark matemático H06: curvatura tidal prescrita, não fonte física."""
import math

for x in [.1,.25,.5,1,1.5,2,2.5]:
    t=2*math.cos(x)*math.cosh(x)
    if abs(t)<=2:
        regime='bounded'; omega=math.acos(t/2)/(2*x)
    else:
        regime='unstable'; omega=math.acosh(abs(t)/2)/(2*x)
    print(f'{x:.2f} {t:.12f} {regime} {omega:.9f}')
# Pontos amostrados não incluem fronteiras marginais.
for x in [.1,.5,1,2]:
    c,s,ch,sh=math.cos(x),math.sin(x),math.cosh(x),math.sinh(x)
    a,b,d,e=ch*c-sh*s,ch*s+sh*c,sh*c-ch*s,sh*s+ch*c
    assert abs(a*e-b*d-1)<1e-12
    assert abs(a+e-2*c*ch)<1e-12
print('4 determinant and 4 trace checks passed')
