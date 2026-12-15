import sqlite3,json,csv,random,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
r=random.Random(2026)
# Por número de faltas, pares (alunos, desistências posteriores)
rows=[]
for f,(n,e) in enumerate([(450,9),(300,15),(150,18),(70,21),(25,10),(5,2)]):
    for i in range(n):
        rows.append([r.choice(['Inglês','Inglês','Espanhol']),r.choice(['Manhã','Tarde','Noite']),f,int(i<e)])
r.shuffle(rows)
rows=[[i]+row for i,row in enumerate(rows,1)]
with open('alunos.csv','w',encoding='utf8',newline='') as file:
    w=csv.writer(file);w.writerow(['id','idioma','turno','faltas','evasao']);w.writerows(rows)
db=sqlite3.connect(':memory:')
sql=Path('indicadores.sql').read_text(encoding='utf8')
db.executescript(sql)
db.executemany('INSERT INTO alunos VALUES(?,?,?,?,?)',rows)
for n,c,e,o in db.execute('SELECT * FROM cenarios'):
    assert c==sum(a[3]>=n for a in rows)
    assert e==sum(a[4] for a in rows if a[3]>=n) and e+o==75
print(db.execute(sql[sql.rindex('SELECT *'):]).fetchall())
data=db.execute('SELECT * FROM grupos').fetchall()
Path('Painel_Educacao.html').write_text(Path('modelo.html').read_text(encoding='utf8').replace('__DATA__',json.dumps(data)),encoding='utf8')
