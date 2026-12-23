from pathlib import Path
import sqlite3
p=Path(__file__).resolve().parent
d=sqlite3.connect((p/'obi.sqlite').as_uri()+'?mode=ro',uri=True)
for row in d.execute('select native_code,count(*),count(distinct piece_id) from occurrences join characters using(char_id) where platform_unexplained_flag=1 group by char_id order by 2 desc limit 8'):print(row)
