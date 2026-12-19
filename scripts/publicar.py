"""Publica no Instagram (@aqnsolutions) o próximo post vencido da pasta fila/.

Cada post é uma pasta fila/AAAA-MM-DDTHHMM_nome/ (horário de Brasília) com
1.jpg (2.jpg, 3.jpg... vira carrossel) e legenda.txt.
Publica todos os posts vencidos (do mais antigo ao mais novo) e move cada pasta
para publicados/.
Usa a Graph API do Facebook com o token de usuário do sistema (não expira).
"""
import json, os, shutil, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

API = "https://graph.facebook.com"
BRT = timezone(timedelta(hours=-3))
TOKEN = os.environ["IG_TOKEN"]
RAW = "https://raw.githubusercontent.com/{repo}/{sha}/".format(
    repo=os.environ["GITHUB_REPOSITORY"], sha=os.environ["GITHUB_SHA"])


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(url + "?" + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erro da API em {path}: {e.read().decode()}")


def wait_ready(cid):
    for _ in range(30):
        st = call("GET", cid, fields="status_code").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            sys.exit(f"Container {cid} com status {st}")
        time.sleep(5)
    sys.exit(f"Container {cid} não ficou pronto")


def due_posts(now):
    out = []
    for name in sorted(os.listdir("fila")) if os.path.isdir("fila") else []:
        try:
            when = datetime.strptime(name.split("_")[0], "%Y-%m-%dT%H%M").replace(tzinfo=BRT)
        except ValueError:
            continue
        if when <= now:
            out.append(name)
    return out


def ig_account():
    pages = call("GET", "me/accounts", fields="name,instagram_business_account{id,username}")["data"]
    return next(p["instagram_business_account"] for p in pages if p.get("instagram_business_account"))


def main():
    if os.environ.get("TESTE"):
        ig = ig_account()
        print(f"Conexão OK: @{ig.get('username')} (id {ig['id']})")
        nxt = sorted(d for d in os.listdir("fila") if not d.startswith("."))
        if nxt:
            img = RAW + urllib.parse.quote(f"fila/{nxt[0]}/1.jpg")
            cid = call("POST", f"{ig['id']}/media", image_url=img, caption="teste")["id"]
            wait_ready(cid)
            print(f"Imagem de {nxt[0]} aceita pelo Instagram (rascunho {cid}, não publicado).")
        return
    names = due_posts(datetime.now(BRT))
    if not names:
        print("Nada vencido na fila.")
        return
    ig = ig_account()
    for i, name in enumerate(names):
        if i:
            time.sleep(20)
        publish(ig, name)


def publish(ig, name):
    folder = os.path.join("fila", name)
    caption = open(os.path.join(folder, "legenda.txt"), encoding="utf-8").read().strip()
    images = sorted(f for f in os.listdir(folder) if f.lower().endswith(".jpg"))
    urls = [RAW + urllib.parse.quote(f"{folder}/{f}") for f in images]
    uid = ig["id"]
    if len(urls) == 1:
        cid = call("POST", f"{uid}/media", image_url=urls[0], caption=caption)["id"]
    else:
        kids = []
        for u in urls:
            k = call("POST", f"{uid}/media", image_url=u, is_carousel_item="true")["id"]
            wait_ready(k)
            kids.append(k)
        cid = call("POST", f"{uid}/media", media_type="CAROUSEL",
                   children=",".join(kids), caption=caption)["id"]
    wait_ready(cid)
    media = call("POST", f"{uid}/media_publish", creation_id=cid)["id"]
    info = call("GET", media, fields="permalink,timestamp")
    os.makedirs("publicados", exist_ok=True)
    dest = os.path.join("publicados", name)
    shutil.move(folder, dest)
    with open(os.path.join(dest, "resultado.json"), "w") as f:
        json.dump({"conta": ig.get("username"), "media_id": media, **info}, f, indent=2)
    print(f"Publicado {name}: {info.get('permalink')}", flush=True)

if __name__ == "__main__":
    main()
