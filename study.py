import sqlite3,csv,collections,pathlib,hashlib
p=pathlib.Path(__file__).resolve().parent
d=sqlite3.connect((p/'obi.sqlite').as_uri()+'?mode=ro',uri=True)
print(hashlib.sha256((p/'obi.sqlite').read_bytes()).hexdigest())
rows=list(d.execute('''select o.piece_id,o.sentence_id,o.occ_id,o.sorted_pos,s.period_major_group,s.obimd_text_ref,l.platform_reference_char,r.platform_reference_char,s.is_complete_strict,s.same_text_group_id,o.sub_label from occurrences o join sentences s using(sentence_id) left join characters l on l.char_id=o.prev_char_id left join characters r on r.char_id=o.next_char_id where o.char_id='OBIMD_M:2lep30tiiz' order by o.occ_id'''))
with (p/'evidence.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('片号 句号 字位ID 序位 组别 辞例 左邻 右邻 严格完整 同文组 子形'.split());w.writerows(rows)
for x in [rows,[a for a in rows if a[6]=='令'],[a for a in rows if a[7]=='以'],[a for a in rows if a[6]=='令' or a[7]=='以']]:print(len(x),len(set(a[0] for a in x)),len(set(a[9] for a in x)),sum(a[8] for a in x))
print(collections.Counter(a[6] for a in rows).most_common(7));print(collections.Counter(a[7] for a in rows).most_common(7))
print([a[1:2]+a[5:6] for a in rows if a[6] not in ('令','貞') and a[7]!='以'][-7:])
print(d.execute("select c.platform_reference_char,count(distinct o.piece_id) n from occurrences o join characters c using(char_id) join characters l on o.prev_char_id=l.char_id where l.platform_reference_char='令' group by c.char_id order by n desc limit 12").fetchall())
print(list(d.execute("select sub_label,period_major_group,count(*),sum(l.platform_reference_char='令'),sum(l.platform_reference_char in ('自','于')) from occurrences o join sentences using(sentence_id) left join characters l on l.char_id=o.prev_char_id where o.char_id='OBIMD_M:2lep30tiiz' group by 1,2")))

