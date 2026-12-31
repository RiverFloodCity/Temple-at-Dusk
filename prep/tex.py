from pathlib import Path
import json,requests,hashlib,time
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
from urllib.parse import urljoin
out=Path('assets/raw/haven');out.mkdir(exist_ok=True,parents=True)
geo=Path('prep/research')
s=requests.Session();s.headers['User-Agent']='TempleDusk / independent Blender short film materials preparation'
def run(name):
 try:
  if name=='skin':
   site='https://static.makehumancommunity.org/assets/assetpacks/index.html'
   r=s.get(site,timeout=15);links=[urljoin(site,i['href']) for i in BeautifulSoup(r.content,'html.parser').select('a[href]') if i.text.strip().lower() in ('makehuman system assets','natural male','natural female')]
   for href in links:
    print('PACK',href)
    j=s.get(href,timeout=15)
    print([urljoin(href,i['href']) for i in BeautifulSoup(j.content,'html.parser').select('a[href]') if '.zip' in i['href']])
   return
  if name=='sky':
   j=s.get('https://api.polyhaven.com/assets?t=hdris',timeout=20).json()
   (geo/'polyhdr.json').write_text(json.dumps(j));print([i for i in j if 'sunset' in j[i]['tags']][:45])
   return
  r=s.get('https://api.polyhaven.com/files/'+name,timeout=18);r.raise_for_status();j=r.json()
  (geo/(name+'.files')).write_text(json.dumps(j))
  for a in ['Diffuse','Rough','Displacement']:
   p=j.get(a,{}).get('2k',{}).get('jpg') or j.get(a,{}).get('1k',{}).get('png')
   if not p:continue
   file=out/(p['url'].rsplit('/',1)[1])
   if file.is_file():continue
   if p['size']>9e6:continue
   resp=s.get(p['url'],timeout=26);resp.raise_for_status()
   assert len(resp.content)==p['size'] and hashlib.md5(resp.content).hexdigest()==p['md5']
   file.write_bytes(resp.content);file.chmod(0o444)
   print(file.name,len(resp.content),flush=True)
 except Exception as e:print(name,e,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,'skin sky marble_01 granite_tile_03 smooth_concrete_floor white_plaster_02 grey_plaster_02 brown_leather rough_linen bark_willow_02 mocha_oak_veneer quatrefoil_jacquard_fabric concrete_floor_worn_001'.split()))
