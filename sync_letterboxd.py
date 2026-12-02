import json, urllib.request, xml.etree.ElementTree as ET, pathlib, re
p=pathlib.Path("letterboxd.json")
old=json.loads(p.read_text()) if p.exists() else {}
html=pathlib.Path("index.html").read_text()
data=json.loads(html.split("const data=",1)[1].split(";let state=",1)[0])
def norm(s): return re.sub(r"[^a-z0-9]","",s.lower())
aliases={7:"Shang-Chi and the Legend of the Ten Rings",15:"X2"}
ns={"l":"https://letterboxd.com"}
req=urllib.request.Request("https://letterboxd.com/1MrMr/rss/",headers={"User-Agent":"RoadToDoomsday/1.0"})
with urllib.request.urlopen(req,timeout=30) as r: root=ET.fromstring(r.read())
for item in reversed(root.findall("./channel/item")):
    title=item.findtext("l:filmTitle",default="",namespaces=ns)
    year=item.findtext("l:filmYear",default="",namespaces=ns)
    date=item.findtext("l:watchedDate",default="",namespaces=ns)
    if not date: continue
    for i,(name,y,ep,poster) in enumerate(data):
        if not ep and str(y)==year and norm(title) in (norm(name),norm(aliases.get(i,name))):
            key=str(i)
            if date>=old.get(key,{}).get("date",""):
                old[key]={"date":date,"rating":item.findtext("l:memberRating",default="",namespaces=ns)}
p.write_text(json.dumps(old,sort_keys=True,indent=2)+"\n")
