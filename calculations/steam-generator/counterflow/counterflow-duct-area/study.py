from circulation import *
options={'Current':{},'125%':dict(ratio=1.25),'150%':dict(ratio=1.5),'175%':dict(ratio=1.75),'Double':dict(ratio=2.),'Triple':dict(ratio=3.),
 'Square':dict(ratio=2.13**2/(2.02*1.12),aspect='square'),
 'Wider':dict(ratio=2.,aspect='wider'),'Taller':dict(ratio=2.,aspect='taller'),
 'Half fixed':dict(ratio=2.,fixed=.5),'All fixed':dict(ratio=2.,fixed=1.),
 'Fine':dict(ratio=2.,n=512),'Old high crown':dict(crown=8.),'Double high crown':dict(crown=8.,ratio=2.)}
if __name__=='__main__':
    data={}
    for k,opt in options.items():
        r=solve(**opt)
        r['options']=opt
        data[k]=r
        print(k,*[round(r[j],4) for j in ('air','salt','heat','airK','cold','center','minWall')],round(r['airLoss']['duct'][1][0],3),flush=True)
    (root/'results.json').write_text(json.dumps(data,indent=2,default=float)+'\n')
