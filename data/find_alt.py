import json,urllib.request,urllib.parse,time
H={"User-Agent":"SainPanier/1.0 (contact@sainpanier.com)"}
P=json.load(open("p50.json"))
NS={"a":1,"b":2,"c":3,"d":4,"e":5}
def search(cat):
    q=f'categories:"{cat}" AND countries:"en:france"'
    u="https://search.openfoodfacts.org/search?"+urllib.parse.urlencode({"q":q,"sort_by":"-unique_scans_n","page_size":60,"fields":"code,product_name,product_name_fr,brands,nutriscore_grade,nova_group,additives_n,nutriments,unique_scans_n"})
    for t in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40)).get("hits",[])
        except Exception as e: time.sleep(3)
    return []
res={}
skip={"2","9","22","34","41","8","28","45","48"}  # eaux, thés, vanille : traités à part
for k,p in P.items():
    if k in skip: continue
    ns=NS.get(p.get("nutriscore_grade"),6); nova=p.get("nova_group") or 4; add=len({a.split(":")[1].rstrip('abcdefghijklmnopqrstuvwxyz')[:5] for a in p.get("additives_tags",[])})
    cats=[c for c in (p.get("categories_tags") or []) if c.startswith("en:")][::-1][:4]
    found=[]
    for c in cats:
        for h in search(c):
            if h.get("code")==p["code"]: continue
            hns=NS.get(h.get("nutriscore_grade"),9); hn=h.get("nova_group") or 9; ha=h.get("additives_n")
            if ha is None or hns>=ns or hn>nova or ha>add: continue
            if hns==9 or hn==9: continue
            found.append((hns,hn,ha,-(h.get("unique_scans_n") or 0),h.get("code"),(h.get("product_name_fr") or h.get("product_name") or "")[:45],str(h.get("brands")),c,str((h.get("nutriments") or {}).get("sugars_100g"))))
        if len([f for f in found if f[0]<=2])>=3: break
        time.sleep(0.5)
    found=sorted(set(found),key=lambda f:(f[0],f[1],f[2],f[3]))
    res[k]=found[:6]
    print(f"\n## {k} {p.get('product_name_fr') or p.get('product_name')} | NS {p.get('nutriscore_grade')} NOVA {nova} add {add} sucre {p['nutriments'].get('sugars_100g')}")
    for f in found[:6]: print("   ",f)
json.dump(res,open("alts.json","w"),ensure_ascii=False)
