#!/usr/bin/env python3
"""
Lê a pasta pública "Taekwondo" no Google Drive e gera data/movimentos.json,
o arquivo que o site usa para montar a página.

Estrutura esperada no Drive (os números definem a ordem no site):

    Taekwondo/
      1 - Faixa Branca (10º Gub)/
        1 - Sogui (Base)/
          01 - Moa Sogui/
            01.jpg, 02.jpg, golpe.gif, video.mp4, descricao.txt

Dentro de cada pasta de movimento:
  - imagens (jpg, png, webp...)  -> fotos, na ordem do nome do arquivo
  - .gif                         -> animações
  - vídeos (mp4, mov...)         -> vídeos tocados pelo player do Drive
  - descricao.txt (ou um Google Doc chamado "descricao") -> texto do movimento

Uso:
    export GOOGLE_API_KEY="sua-chave"
    python scripts/atualizar_dados.py

A pasta Taekwondo precisa estar compartilhada como
"Qualquer pessoa com o link pode ver" para a chave de API conseguir ler.
Só usa a biblioteca padrão do Python.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

PASTA_RAIZ = os.environ.get("DRIVE_PASTA_RAIZ", "16buo8zGaJRQRYls1uvfKAZ1d7daP0we-")
API = "https://www.googleapis.com/drive/v3/files"
SAIDA = Path(__file__).resolve().parent.parent / "data" / "movimentos.json"
FOLDER = "application/vnd.google-apps.folder"
GDOC = "application/vnd.google-apps.document"
NOMES_DESCRICAO = {"descricao", "descrição", "descricao.txt", "descrição.txt"}


def chave():
    k = os.environ.get("GOOGLE_API_KEY")
    if not k:
        sys.exit("Defina a variável GOOGLE_API_KEY com uma chave da API do Google Drive.")
    return k


def get(url, params):
    params = dict(params, key=chave())
    with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=60) as r:
        return r.read()


def listar(pasta_id):
    itens, token = [], None
    while True:
        params = {
            "q": f"'{pasta_id}' in parents and trashed = false",
            "fields": "nextPageToken, files(id, name, mimeType)",
            "pageSize": 1000,
            "orderBy": "name",
        }
        if token:
            params["pageToken"] = token
        dados = json.loads(get(API, params))
        itens += dados.get("files", [])
        token = dados.get("nextPageToken")
        if not token:
            return sorted(itens, key=lambda f: f["name"].lower())


def texto(arquivo):
    if arquivo["mimeType"] == GDOC:
        raw = get(f"{API}/{arquivo['id']}/export", {"mimeType": "text/plain"})
    else:
        raw = get(f"{API}/{arquivo['id']}", {"alt": "media"})
    return raw.decode("utf-8-sig", errors="replace").strip()


def separar_ordem(nome):
    m = re.match(r"^\s*(\d+)\s*[-–.]\s*(.+?)\s*$", nome)
    return (int(m.group(1)), m.group(2)) if m else (999, nome.strip())


def separar_parenteses(nome):
    m = re.match(r"^(.*?)\s*\((.+)\)\s*$", nome)
    return (m.group(1), m.group(2)) if m else (nome, "")


def tipo_midia(mime, nome):
    if mime == "image/gif" or nome.lower().endswith(".gif"):
        return "gif"
    if mime.startswith("image/"):
        return "imagem"
    if mime.startswith("video/"):
        return "video"
    return None


def ler_conteudo(pasta_id):
    """Devolve (midia, descricao, subpastas) de uma pasta."""
    midia, descricao, subpastas = [], "", []
    for f in listar(pasta_id):
        if f["mimeType"] == FOLDER:
            subpastas.append(f)
        elif Path(f["name"]).stem.lower() in {"descricao", "descrição"} or f["name"].lower() in NOMES_DESCRICAO:
            descricao = texto(f)
        else:
            t = tipo_midia(f["mimeType"], f["name"])
            if t:
                midia.append({"id": f["id"], "tipo": t, "nome": f["name"]})
    return midia, descricao, subpastas


def montar():
    faixas = []
    for pf in listar(PASTA_RAIZ):
        if pf["mimeType"] != FOLDER:
            continue
        ordem, titulo = separar_ordem(pf["name"])
        nome, gub = separar_parenteses(titulo)
        print(f"Lendo {pf['name']}...")
        categorias = []
        for pc in listar(pf["id"]):
            if pc["mimeType"] != FOLDER:
                continue
            c_ordem, c_titulo = separar_ordem(pc["name"])
            c_nome, c_sub = separar_parenteses(c_titulo)
            c_midia, c_desc, subpastas = ler_conteudo(pc["id"])
            movimentos = []
            for pm in subpastas:
                m_ordem, m_nome = separar_ordem(pm["name"])
                m_midia, m_desc, _ = ler_conteudo(pm["id"])
                movimentos.append({"ordem": m_ordem, "nome": m_nome, "pasta": pm["id"],
                                   "descricao": m_desc, "midia": m_midia})
            categorias.append({"ordem": c_ordem, "nome": c_nome, "subtitulo": c_sub,
                               "pasta": pc["id"], "descricao": c_desc, "midia": c_midia,
                               "movimentos": sorted(movimentos, key=lambda m: m["ordem"])})
        faixas.append({"ordem": ordem, "nome": nome, "gub": gub, "pasta": pf["id"],
                       "categorias": sorted(categorias, key=lambda c: c["ordem"])})
    return {
        "atualizado_em": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pasta_raiz": PASTA_RAIZ,
        "faixas": sorted(faixas, key=lambda f: f["ordem"]),
    }


if __name__ == "__main__":
    dados = montar()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(len(c["movimentos"]) for f in dados["faixas"] for c in f["categorias"])
    com_midia = sum(1 for f in dados["faixas"] for c in f["categorias"] for m in c["movimentos"] if m["midia"])
    print(f"OK: {len(dados['faixas'])} faixas, {total} movimentos ({com_midia} com mídia) -> {SAIDA}")
