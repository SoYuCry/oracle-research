import requests,concurrent.futures,re,pathlib
D=pathlib.Path('oracle-research')
def get(u):
 try:
  r=requests.get(u,timeout=10);print(u,r.status_code)
  if 'hugging' in u:print([x['id'] for x in r.json()][:18])
  elif 'github' in u:print([x['full_name'] for x in r.json()['items']][:12])
  else:
   s=r.content.decode();print([(a,b) for a,b in re.findall('href="(/companyinfo/[^\"]+)"[^>]*title="([^"]+)"',s) if '释读' in b]); print(' '.join(re.sub('<[^>]*>',' ',s).split())[1490:1580]);(D/'5.html').write_bytes(r.content)
 except Exception as e:print(str(e)[:55])
with concurrent.futures.ThreadPoolExecutor(6) as t:list(t.map(get,['https://huggingface.co/api/datasets?search=oracle-bone','https://huggingface.co/api/datasets?search=甲骨文','https://api.github.com/search/repositories?q=甲骨文+卜辞','https://www.wzbwg.com/company/type/type/23/p/5','https://api.github.com/search/repositories?q=oracle+bone+corpus']))
