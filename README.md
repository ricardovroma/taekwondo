# Taekwondo · Currículo de Graduação

Site de uma página com todos os movimentos do currículo de graduação, faixa por faixa,
com fotos, GIFs, vídeos e descrições. O conteúdo fica no Google Drive; o site só lê.

## Como funciona

```
Google Drive (pasta Taekwondo)  ──►  scripts/atualizar_dados.py  ──►  data/movimentos.json  ──►  index.html
        fotos, GIFs, vídeos,              lê as pastas                  lista de faixas,           monta a
        descricao.txt                                                   movimentos e mídia         página
```

- `index.html`: o site inteiro (busca, filtro por faixa e modo estudo).
- `data/movimentos.json`: gerado pelo script. Não precisa editar à mão.
- `data/teoria.json`: Iron, Kuryong, pontos vulneráveis e variações. Editado à mão.
- `scripts/atualizar_dados.py`: lê o Drive e regrava `data/movimentos.json`.
- `.github/workflows/atualizar-dados.yml`: roda o script todo dia e também pelo botão na aba Actions.

## Como adicionar conteúdo

Dentro da pasta do movimento no Drive (ex.: `Taekwondo/3 - Faixa Amarela (8º Gub)/3 - BalKiSull (Técnica de pé)/03 - Bandal Tchagui/`):

| Arquivo | Vira no site |
|---|---|
| `01.jpg`, `02.jpg`… | Fotos, na ordem do nome |
| `golpe.gif` | GIF animado |
| `video.mp4` | Vídeo (player do Drive) |
| `descricao.txt` ou um Google Doc chamado `descricao` | Texto explicativo do movimento |

Depois rode a action **Atualizar dados do Drive** (aba Actions → Run workflow), ou espere a execução diária.

## Configuração (uma vez só)

1. **Drive público:** compartilhe a pasta `Taekwondo` como "Qualquer pessoa com o link pode ver".
2. **Chave da API do Google Drive:**
   - Em https://console.cloud.google.com crie um projeto e ative a **Google Drive API**.
   - Em *APIs e serviços → Credenciais*, crie uma **chave de API** e restrinja-a à Google Drive API.
   - No GitHub: *Settings → Secrets and variables → Actions → New repository secret*, nome `GOOGLE_API_KEY`.
3. **GitHub Pages:** *Settings → Pages → Deploy from a branch → main / (root)*.

## Rodar localmente

```bash
export GOOGLE_API_KEY="sua-chave"
python scripts/atualizar_dados.py
python -m http.server 8000   # abra http://localhost:8000
```
