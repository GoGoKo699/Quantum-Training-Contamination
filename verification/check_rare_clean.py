from math import ceil,sqrt
for a in [.5,.125,.01,.0001]:
    for N in [1,50,20000,10**9]:
        m=max(1/a,(N/a)**(1/3))
        r=ceil(m)
        assert 4/(32*a)*(1/r+N/r**3)<=.2500000001
        for d in [2,50,500,10**6]:
            if a*d>1:assert 1/(32*a)<=ceil(sqrt(d/a)/4)<=d-1
            u=max((N*a*a)**(-1/3),(d*a)**(-.5))
            if u<1:
                t=a*u
                assert 2*t/a+2/(a*N*t)+2/(d*t)+4/(N*t*t)<=10.00001*u
print('Matched threshold and prior inequalities OK')
