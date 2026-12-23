import requests,re,concurrent.futures,pathlib
D=pathlib.Path('oracle-research')
def get(i):
 try:
  u='https://www.wzbwg.com/'+('companyinfo/11339' if i==0 else 'company/type/type/23/p/'+str(i)) if i<10 else 'https://raw.githubusercontent.com/Ivan666jjj/yigezi/HEAD/README.md'
  r=requests.get(u,timeout=9);s=r.content.decode('utf8','ignore');(D/f'{i}.html').write_bytes(r.content)
  if i==10:print(s[:450]);return
  print(i,[(a,b) for a,b in re.findall('href="(/companyinfo/.*?)" target="" title="([^"]+)"',s) if '释读' in b or '评选' in b][:6]);
  if not i:print(' '.join(re.sub('<[^>]*>',' ',s).split()).split('成果申报')[-1][:580])
 except:print('failed',i)
with concurrent.futures.ThreadPoolExecutor(6) as t:list(t.map(get,[0,1,2,3,4,10]))
