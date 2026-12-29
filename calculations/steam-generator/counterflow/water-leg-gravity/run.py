from screen import *
cases=[('bands','split',0),('bands','dry',0),('bands','full',0),('bands','split',.5),('bands','split',1),('free','split',0),('guided','split',0),('guided','split',1),('first','split',0),('first','split',1)]
def summary():
    totals=[]; paths=[]
    for mode,fluid,portion in cases:
        a,b=solve(mode,content=fluid,transfer=portion,save_modes=(mode,fluid,portion)==cases[0])
        print(*[round(float(i),3) if type(i)!=str else i for i in a.values()])
        totals.append(a);paths+=b
    for rows,filename in ((totals,'cases.csv'),(paths,'legs.csv')):
        with open(here/filename,'w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0]); writer.writeheader()
            writer.writerows(rows)
if __name__=='__main__':summary()
