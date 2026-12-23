import sqlite3 as s
d=s.connect('file:oracle-research/obi.sqlite?mode=ro',uri=True)
for t in ['characters','sentences','occurrences','glyphs_std']:
 a=d.execute('select * from '+t);print([(x[0],str(y)[:28]) for x,y in zip(a.description,a.fetchone())])
