# NextTrack 0.3 — app autónoma para iPhone

Leitor de DJ com sugestões da próxima faixa, música gratuita do Audius e tops de 6 países.
Funciona só no iPhone, sem o PC, em casa ou fora. Uso pessoal.

## Publicar (uma vez, ~10 min, no PC)

1. Em github.com, entra na tua conta → **New repository**.
   Nome: `nexttrack` · **Public** (o GitHub Pages gratuito exige repositório público) → **Create repository**.
2. Na página do repositório vazio, clica em **uploading an existing file**.
   Arrasta **todo o conteúdo** desta pasta (incluindo as pastas `.github`, `data` e `scripts`) → **Commit changes**.
   - No Windows, se não vires a pasta `.github`: Explorador → Ver → Mostrar → Itens ocultos.
3. **Settings → Pages** → Source: *Deploy from a branch* → Branch: `main` / `(root)` → **Save**.
   Ao fim de 1–2 minutos aparece o endereço: `https://O-TEU-UTILIZADOR.github.io/nexttrack/`
4. **Actions** → (se pedir, ativa as Actions) → **Atualizar tops por país** → **Run workflow**.
   Isto gera os tops dos 6 países; depois repete-se sozinho todas as segundas-feiras.
   - Se falhar com erro de permissão: Settings → Actions → General → Workflow permissions →
     **Read and write permissions** → Save, e corre outra vez.

## Instalar no iPhone

1. No **Safari**, abre `https://O-TEU-UTILIZADOR.github.io/nexttrack/`
2. Partilhar → **Adicionar ao ecrã principal** → Adicionar.
3. Abre sempre pelo ícone (o iPhone guarda os dados do ícone à parte dos do Safari).

## O que fica onde

| O quê | Onde |
|---|---|
| App | GitHub Pages (abre mesmo sem rede, depois da primeira vez) |
| Música do Audius | Streaming direto do Audius — precisa de internet (~150 MB/hora a 320 kbps) |
| Os teus ficheiros (MP3/WAV/FLAC) | Dentro da app, neste iPhone. Tocam sem internet. O iPhone pode apagá-los se ficar sem espaço |
| Biblioteca, sessões, aprendizagem | Neste iPhone. Ajustes → **Guardar cópia** de vez em quando |
| Tops por país | `data/charts.json`, atualizado todas as semanas pelo GitHub |

## Mistura

- Decks A/B com play, cue, sync, tempo ±10% (keylock), EQ 3 bandas e crossfader.
- Automix com troca de graves a meio e crossfade de 8/16/32 s.
- Faixas do Audius com 🔒: a licença do artista não permite alterar o tempo → só crossfade.
- Se o Audius não deixar aplicar efeitos ao áudio no teu iPhone (depende das definições dos servidores dele),
  a app avisa em Ajustes e passa a tocar sem EQ, com corte direto entre faixas. Os teus ficheiros mantêm todos os efeitos.

## Limitações

- Sync acerta o BPM mas não alinha as batidas.
- Bloquear o ecrã pode parar o som (limite do Safari) — mantém o ecrã ligado.
- Biblioteca separada da versão de PC (v0.2). A cópia de segurança permite levar os dados de um para o outro mais tarde.
- Testado no Chrome em modo iPhone com um Audius simulado (com e sem permissão de efeitos); ainda não num iPhone real nem com o Audius real.
