"""Read back the cut, review site and full proxy after conform. No changes to media."""
from pathlib import Path
from collections import Counter
import csv, json, re, subprocess, runpy, wave
from urllib.parse import unquote
root = Path.cwd().resolve()
assert root.name == "Journey"
movie = Path("preview/Architectural_Journey_Preview.mp4")
page = Path("preview/Review.html")
meta = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
    "stream=index,codec_type,codec_name,width,height,duration,nb_frames,avg_frame_rate,sample_rate,channels:chapter=start_time,end_time:chapter_tags=title",
    "-of","json",movie]))
v, = [s for s in meta["streams"] if s["codec_type"]=="video"]
a, = [s for s in meta["streams"] if s["codec_type"]=="audio"]
assert (v["codec_name"], v["width"], v["height"], v["avg_frame_rate"])==("h264",768,384,"24/1")
assert (a["codec_name"],a["sample_rate"],a["channels"])==("aac","48000",2)
with wave.open("sound/Atrium.wav") as w:
    samples=w.getnframes()
    assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(48000,2,3)
shots=runpy.run_path("plans/slate.py")["rows"]
html=page.read_text()
cards=json.loads(re.search(r"const shots=(\[.*?\]);\n",html)[1])
edit=list(csv.DictReader(Path("cut/slate.csv").open(encoding="utf-8-sig")))
stages=list(csv.DictReader(Path("cut/Scenes.csv").open(encoding="utf-8-sig")))
t=0
roles=Counter()
dur=Counter()
chap=Counter()
scene_files=set()
lens=[]
for r,card,ed,link in zip(shots,cards,edit,stages,strict=True):
    key=r['id']
    assert key==ed['编号']==card['id']==link['镜号']
    assert r['label']==ed['建筑信息']==card['title']==link['建筑内容']
    assert r['sec']==card['sec']==float(ed['秒'])==float(link['秒'])
    assert r['live']==card['cast'] and card['start']*24==t
    assert card['scene']+'.blend'==link['文件']
    scene_files.add(link["文件"])
    assert (Path("scenes")/link["文件"]).is_file()
    for ext in ([".jpg","b.jpg"] if card["cast"] else [".jpg"]):
        assert (page.parent/"stills"/(key+ext)).stat().st_size>1000
    t+=round(24*r['sec'])
    dur[r['role']]+=r['sec']
    roles[r['role']]+=1
    chap[r['chapter']]+=r['sec']
    lens.append(r['mm'])
assert t==int(v["nb_frames"]) and samples==2000*t and t/24==float(v["duration"])==float(a["duration"])
assert Path("Journey_Edit.blend").stat().st_size>20000
tc=0
for (name,seconds),ch in zip(chap.items(),meta["chapters"],strict=True):
    assert name==ch["tags"]["title"] and tc==float(ch["start_time"])
    tc+=seconds
    assert tc==float(ch["end_time"])
for doc in [Path("README.md"), Path("art/Notes.md"), Path("art/Projection.md"), page]:
    if doc==page: links=re.findall(r'(?:src|href)="([^"]+)"',doc.read_text().split('<script>')[0])
    else: links=re.findall(r"\]\(([^)]+)\)",doc.read_text())
    for url in links:
        if url.startswith("https://"):continue
        path=doc.parent/unquote(url)
        assert path.is_file(), (path,doc)
print('checked',len(shots),'cameras in',len(scene_files),'files;',len(chap),'chapters;',t,'pictures;',samples,'samples')
print(dict(roles),dict(dur),'focal lengths',min(lens),max(lens))
print('video',v,'audio',a,'chapters',meta['chapters'])
print('local media references OK')

