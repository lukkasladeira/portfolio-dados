from pathlib import Path
import csv,random,sqlite3,json,os
os.chdir(Path(__file__).parent)
r=random.Random(42)
db=sqlite3.connect(':memory:')
db.executescript(Path('analise.sql').read_text(encoding='utf8'))
rows=[]
for i in range(1,12001):
    produto,valor,risco=r.choices([('Pessoal',4800,.14),('Veículos',31000,.06),('Consignado',10500,.035),('Reforma',15500,.09)],[40,25,20,15])[0]
    trimestre=r.randint(1,4)
    saldo=int(valor*r.uniform(.35,1.65))
    atraso=r.randint(90,180) if r.random()<risco*(1.2-.08*trimestre) else r.choice([0,0,0,0,r.randint(1,89)])
    rows.append((i,produto,str(trimestre)+'T25',saldo,atraso))
with open('carteira.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f);w.writerow(['id','produto','trimestre','saldo','atraso']);w.writerows(rows)
db.executemany('INSERT INTO carteira VALUES (?,?,?,?,?)',rows)
data=db.execute('SELECT * FROM resumo ORDER BY trimestre,produto').fetchall()
assert len(data)==16 and sum(x[2] for x in data)==len(rows)
assert sum(x[5] for x in data)==sum(x[3] for x in rows if x[4]>=90)
assert sum(x[3] for x in data)==sum(x[4]>=90 for x in rows)
print(*db.execute('SELECT * FROM indicadores ORDER BY atraso_brl DESC'),sep='\n')
print(db.execute('SELECT sum(contratos),sum(casos),sum(total),sum(em_atraso) FROM resumo').fetchone())
if Path('modelo.html').exists():
    Path('Painel.html').write_text(Path('modelo.html').read_text(encoding='utf8').replace('__DADOS__',json.dumps(data)),encoding='utf8')
