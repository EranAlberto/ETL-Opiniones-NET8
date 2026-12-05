import sqlite3
from pathlib import Path
sql = Path(__file__).resolve().parents[1] / 'src/ETL.Opiniones/Sql'
db = sqlite3.connect(':memory:')
db.execute('PRAGMA foreign_keys=ON')
db.executescript((sql/'dimensiones.sql').read_text())
db.executescript((sql/'facts.sql').read_text())
# Datos controlados: 5 opiniones por fuente, no son una extraccion real.
rows = [dict(fuente=f, id=str(i), cliente=f'Cliente {i}', fecha=None if f=='API REST' else f'2026-11-0{i}') for f in ('CSV','Base de datos','API REST') for i in range(1,6)]
for run in range(2):
    before=db.total_changes
    with db:
        for r in rows:
            for stmt in (sql/'cargar.sql').read_text().split(';'):
                if stmt.strip(): db.execute(stmt,r)
        inserted=sum(db.execute((sql/'cargar_facts.sql').read_text(),r).rowcount for r in rows)
    count=db.execute('SELECT COUNT(*) FROM FactOpiniones').fetchone()[0]
    print(f'Corrida {run+1}: nuevos={inserted}, total={count}')
    assert count==15 and inserted==(15 if run==0 else 0)
print('Por fuente:',db.execute('SELECT Nombre,SUM(Cantidad) FROM FactOpiniones JOIN DimFuente USING(FuenteId) GROUP BY Nombre').fetchall())
assert not db.execute('PRAGMA foreign_key_check').fetchall()
assert db.execute('SELECT COUNT(*) FROM FactOpiniones WHERE FechaId=0').fetchone()[0]==5
print('Integridad:',db.execute('PRAGMA integrity_check').fetchone()[0])
