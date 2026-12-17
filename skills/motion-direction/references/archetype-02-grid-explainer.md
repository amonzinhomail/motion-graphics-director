# Arquétipo 02 — Editorial Grid Kinetic Explainer (*Light Paper*)

> Baseado na análise forense de `02_6BC7ceEem.mp4` (*Kinetic Typography & Motion Design Reel*, 9:16 `720×1280`, `29.97 fps`, `17.89s`, 7 cenas em 2 Atos).

## 1. Macroestrutura em 2 Atos
- **Ato I — Hook (`0.0–2.5s`, Cenas 1–2):** Canvas branco `#FEFEFE` com grid `84.3×84.3 px` (`#C7C7C7`) e máscara radial (fade nas bordas). Abre com card índigo (`#220DA6`) expandindo de `4px` de altura + morph de `border-radius` (`4px → 36px` em `10f`) + esfera 3D lima (`#D6FD7C`) quicando.
- **Ato II — Explainer (`2.5–17.9s`, Cenas 3–7):** Hard cut no beat para **papel milimetrado `#DADADA`** com grid contínuo `43.5×43.5 px` (`#C0C0C0`) e leve vinheta lateral (`~12 px`), atuando como **canvas infinito** para pans horizontais e verticais.
- **Ritmo:** Média `2.55s` (`76.5f`) por cena — rápido no hook (`1.17–1.40s`), moderado na absorção de dados/conceitos (`2.70–3.87s`), golpes concisos no fechamento (`2.24s`).

## 2. Movimentos-Assinatura & Transições
- **Blur-to-Sharp Per-Character Reveal:** Varredura esq→dir em `14–21f` (`blur 28–40px → 0`, `opacity 0 → 1`) para palavras-chave.
- **Micro-Float Ascendente:** `translateY +10px → 0`, `opacity 0 → 1` em `8–10f` (`cubic-bezier(0.22, 1, 0.36, 1)`), palavra a palavra sincronizado à sílaba tônica.
- **4-Font Kinetic Flash (`that`):** `steps(1)` ciclando **4 fontes distintas em exatamente `3f` (`100ms`, 10 Hz) cada** (Serif Italic → Condensed Serif → Brush Script → Oblique Sans) imediatamente antes de um hard cut de mudança de ato.
- **Contador Exponencial (`0 → 35,000`):** `33f` (`1.10s`) com curva `easeOutQuart` (>80% do valor na 1ª metade) + halo radial âmbar `#E4CFB7`.
- **Morph Geométrico + Trim Paths:** Círculo → losango 45° → peça de quebra-cabeça esculpida por bolinha satélite; barras crescendo `scaleY 0→1` (`stagger 2–3f`) + seta em `Trim Paths`.
- **UI Selection Boxes (`Faster / Sharper / Effective`):** Pop de opacidade em `1f` no click de áudio + micro-expansão horizontal (`~24px` em `8–10f`) em caixa `1.5px dashed #2B2B2B` com 4 pontos de vértice `8px`.
- **Transições (Zero Crossfade):** Whip-pans contínuos no eixo X (`9f`) e Y (`10–11f`), hard cuts secos no beat (com `4f` de respiro no grid vazio), e **Match-Dot Cut** (`f468–470`: ponto vermelho central expande em 4 anéis concêntricos 3D `rotateY -35°` atingidos por dardo com recuo `1.0→0.94→0.97`).

## 3. Paleta 85/10/5 & Craft
- **Luminância sempre alta (`Y = 192–244`):** `85%` neutro (`#FEFEFE`/`#DADADA` + tinta `#191919`/`#212121`), `1–2` acentos por cena: Índigo `#220DA6` + Lima `#D6FD7C`, Âmbar `#EEA229`, Roxo `#8418CE`, Barras (Teal `#60C2C1→#3F8098`, Índigo `#7769C8→#4A3BA6`, Magenta `#E17499→#B0457D`, Âmbar `#EEA442→#DF5334`), Ameixa `#712874`, Carmesim `#A6252E` + Petróleo `#215C75`.
- **Craft:** Drop shadows direcionais suaves (`15–25%`), estrelas côncavas de 4 pontas (incluindo versão com Gaussian blur `~20px` em foreground para bokeh), mix estratégico de vetores com 3 assets 3D/fotorrealistas (esfera, cérebro, alvo+dardo), `60–75%` de espaço negativo e SFX táteis sincronizados a cada micro-evento.

## 4. Tipografia
- **Dupla Obrigatória:** *Editorial Serif Italic* (voz narrativa) + *Neo-Grotesque Bold* (termos-chave/números) + *Ultra-Condensed Heavy* com gradiente `#000000→#8B8B8B` (clímax ~3× maior).
- **Regras:** *Mixed Editorial Case* (maiúsculas conceituais no meio da frase), `ALL CAPS` só na palavra final (`SKILLS`), alinhamento à esquerda (`12–22%` margem) e omissão de conectivos para simetria.
