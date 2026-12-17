# Projeto: apostila de Taekwondo em forma de site

Responda sempre em português.

## Objetivo
Site público de uma página (GitHub Pages) para estudar e decorar os movimentos do currículo de
graduação de Taekwondo, faixa por faixa, com fotos, GIFs animados, vídeos e descrições.
A ideia original era um PDF, mas o projeto virou site porque GIF e vídeo não animam dentro de PDF.

## Onde fica cada coisa
- Repositório: https://github.com/ricardovroma/taekwondo (público, branch `main`)
- Site (depois que o Pages estiver ligado): https://ricardovroma.github.io/taekwondo
- Conteúdo (fotos, vídeos, descrições): Google Drive, pasta "Taekwondo" da conta ricardovroma@gmail.com.
  ID da pasta raiz: `16buo8zGaJRQRYls1uvfKAZ1d7daP0we-`

## Estrutura no Drive (o número no começo do nome define a ordem)
```
Taekwondo/
  1 - Faixa Branca (10º Gub)/
  2 - Faixa Branca com Amarela (9º Gub)/
  3 - Faixa Amarela (8º Gub)/
  4 - Faixa Amarela com Verde (7º Gub)/
  5 - Faixa Verde (6º Gub)/
```
As categorias têm sempre o mesmo número em todas as faixas:
`1 - Sogui (Base)`, `2 - SonKiSull (Técnica de mãos)`, `3 - BalKiSull (Técnica de pé)`, `4 - Poomsae`,
`5 - Matcho Kiorugui` (não existe na faixa branca), `6 - Iron (Teoria)`, `7 - Kuryong (Comandos)` (só na faixa branca).

Dentro de cada categoria há uma pasta por movimento, por exemplo `03 - Bandal Tchagui`. São 100 movimentos ao todo.
Iron e Kuryong não têm subpastas.

Na pasta de cada movimento vão: imagens (`01.jpg`, `02.jpg`…), `.gif`, vídeos (`.mp4`) e `descricao.txt`
(ou um Google Doc chamado `descricao`).

## Arquivos do repositório
- `index.html`: o site inteiro, com HTML, CSS e JS num arquivo só e sem build. Tem:
  - escolha de faixa por gub;
  - busca que ignora acentos;
  - cartões por movimento, com miniaturas e zoom de foto;
  - vídeo que só carrega quando a pessoa toca (iframe `drive.google.com/file/d/ID/preview`);
  - "Modo estudo", que borra o nome e a descrição até tocar no cartão (fica salvo no localStorage);
  - seção de teoria.

  Endereço das imagens: `lh3.googleusercontent.com/d/ID=w1000`. O GIF usa o mesmo endereço sem `=w1000`, para continuar animando. Se falhar, a página usa a miniatura `drive.google.com/thumbnail?id=ID`.
  As cores das faixas ficam no objeto `CORES`.
- `data/movimentos.json`: **gerado pelo script, não editar à mão.** Formato: `faixas[] > categorias[] > movimentos[]`.
  Cada movimento tem `ordem`, `nome`, `pasta` (ID no Drive), `descricao` e `midia[]` (`{id, tipo: imagem|gif|video, nome}`).
- `data/teoria.json`: editado à mão. Tem Iron, Kuryong (termo e significado), pontos vulneráveis e as variações das notas de rodapé, separados pelo número da faixa.
- `data/referencias.json`: editado à mão. Vídeos de referência do YouTube por movimento, com a chave sendo o ID da pasta do movimento no Drive. São exibidos com o player oficial (youtube-nocookie), nunca baixados, e aparecem depois da mídia própria do Drive com o selo "referência · YouTube". Por enquanto só Ap Tchagui (10º Gub) e Saju Dirugui (10º e 9º Gub) têm referência, como teste.
- `scripts/atualizar_dados.py`: usa só a biblioteca padrão do Python. Lê o Drive pela API v3 com uma chave de API (`GOOGLE_API_KEY`) e regrava `data/movimentos.json`.
- `.github/workflows/atualizar-dados.yml`: roda o script todo dia e também pelo botão "Run workflow", e faz commit se algo mudou. Usa o secret `GOOGLE_API_KEY`.

## Pendências
1. Ligar o GitHub Pages: Settings > Pages > Deploy from a branch > `main` / root.
2. Criar a chave de API da Google Drive API no Google Cloud e salvar no secret `GOOGLE_API_KEY`.
3. Compartilhar a pasta Taekwondo no Drive como "qualquer pessoa com o link pode ver". Sem isso, nem a API nem o site conseguem ler as fotos e os vídeos.
4. Corrigir o erro de digitação que veio da imagem original: a pasta `05 - Hansonal Olgul Pakat Maki` (Faixa Amarela > SonKiSull) deveria ser "Hansonnal".
5. Subir as primeiras fotos e vídeos e testar o fluxo completo.

## Ideias para depois
- Script que gera GIF a partir dos vídeos (ffmpeg) e salva na mesma pasta.
- Modo quiz ou flashcards, embaralhando os movimentos da faixa.
- Mais faixas acima da verde, quando houver o currículo.

## Preferências
- Site simples: um arquivo só, sem framework e sem build.
- Pensado para celular primeiro.
