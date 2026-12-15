import json, math, pathlib, mpmath as mp
mp.mp.dps=35
root=pathlib.Path(__file__).parent
zeros=[]
for i in range(1,51):
    z=mp.zetazero(i)
    assert abs(mp.zeta(z))<mp.mpf('1e-25')
    zeros.append({'id':i,'re':0.5,'t':mp.nstr(z.imag,26),'source':'mpmath zetazero; checked |zeta| < 1e-25 at 35 dps'})
primes=[]
sieve=bytearray(b'\x01')*100001
sieve[:2]=b'\x00\x00'
for i in range(2,math.isqrt(100000)+1):
    if sieve[i]: sieve[i*i::i]=b'\x00'*len(sieve[i*i::i])
for x in [10,100,1000,10000,100000]:
    primes.append({'x':x,'pi':sum(sieve[:x+1]),'estimate':x/math.log(x)})
lessons=[{'title':'The zeta function','body':'For real s greater than 1, ζ(s) is the sum of 1/nˢ over positive integers. Analytic continuation extends it to complex numbers except a pole at s=1.'},{'title':'Complex numbers','body':'Write s=σ+it. The horizontal coordinate σ is the real part; the vertical coordinate t is the imaginary part.'},{'title':'The critical strip','body':'The nontrivial zeros occupy the strip 0<σ<1. The critical line is σ=1/2.'},{'title':'The Riemann hypothesis','body':'The conjecture states that all nontrivial zeros have real part 1/2. Checking finitely many zeros is not a proof.'},{'title':'Prime numbers and zeta','body':'The Euler product relates the zeta function to all prime numbers for real part greater than 1. The zeros are deeply connected to fluctuations in prime counting.'}]
sections=['Zeta Function','Critical Strip','Domain Coloring','3D Visualization']
visuals=[{'section':s,'id':i+1,'title':f't = {i*20}–{(i+1)*20}','start':i*20,'end':(i+1)*20,'source':'https://dlmf.nist.gov/25.18'} for s in sections for i in range(5)]
data={'zeros':zeros,'primes':primes,'lessons':lessons,'visuals':visuals,'sources':[{'title':'NIST DLMF: Zeta zeros','url':'https://dlmf.nist.gov/25.10'},{'title':'NIST DLMF: Computation','url':'https://dlmf.nist.gov/25.18'},{'title':'NIST DLMF: Definitions','url':'https://dlmf.nist.gov/25.2'},{'title':'mpmath zeta functions','url':'https://mpmath.org/doc/current/functions/zeta.html'}]}
(root/'catalog.json').write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
print('Zero count:',len(zeros),'; prime counts:',[r['pi'] for r in primes])
