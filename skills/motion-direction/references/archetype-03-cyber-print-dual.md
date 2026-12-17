# Arquétipo 03 — Cyber-Print Dual Mode + Talking Head Minimalista

> Baseado na análise forense de `03_2ghDTurYa.mp4` (*Motion inspiration - 2025*, `@lucas.edithh`, 9:16 `720×1280`, `30 fps`, `37.86s`, 13 blocos em 2 Atos).

## 1. Arquitetura de Retenção em 2 Atos
- **Ato 1 — Hook de Alta Densidade (`00:00–17.90s`, ~47%):** **5 blocos de Motion Graphics puro (`14.57s`)** intercalados por **2 micro-âncoras de Talking Head** (`0.87s` e `2.33s`) para conexão humana. Novos beats visuais/tipográficos a cada `0.65–1.10s`.
- **Ato 2 — Autoridade & Conversão (`17.90–37.86s`, ~53%):** Talking Head contínuo em ambiente *moody* escuro dividido por **Film Burns analógicos** (`10–15f`) escondendo *jump cuts*, fechando em **Outro Emoldurado (`2.11s`)** onde o vídeo encolhe para `~67%` sobre matte preto `#000000` com `"2025"` cromado quebrando a borda esquerda (*frame-break*).

## 2. Movimentos, 2.5D & Transições
- **Easing:** `Expo/Quintic Out` (`cubic-bezier(0.16, 1, 0.3, 1)`) com **micro-drift contínuo em eixo Z (`2–5%/s`)** — nunca estático.
- **Depth of Field em Eixo Z (Hook):** Palavras distribuídas em planos Z; conforme a câmera avança, palavras anteriores recuam e recebem *Camera Lens Blur* progressivo enquanto a nova entra nítida.
- **Metáforas Físicas & UI:** Conectores coaxiais metálicos 3D em tensão estática que desconectam em *snap-back* simétrico (`11f`) no beat de `"is dead!"`; seleção de texto estilo iOS com pino circular + 4 cursores vazados orbitando em 3 planos Z; 3 balões DM saltando de portal circular preto com o 3º **quebrando a borda do portal** em 2.5D e projetando sombra halftone.
- **Match Cut Geométrico na Inversão de Luminância:** Polilinha vermelha-laranja (`#E45A34`) mantém exatamente a mesma trajetória na tela através de um flash branco de `2f` enquanto o fundo inverte de `7.3%` para `84.4%` de luminância.
- **Cola Universal — 7 Film Burns / Light Leaks 16mm/35mm:** Overlays reais (`Screen/Add`, `10–15f` / `0.33–0.50s`) em carmesim, cobalto, violeta, verde e branco (com linha de emenda *splice*), unindo MG ↔ Talking Head e mascarando *jump cuts*.

## 3. Paleta Dual & Craft Global
- **Modo Escuro (`1–8%` lum):** `#000001`, `#0A131C`, `#1B2A33` + texto **marfim quente `#FDEDD2`/`#FBEBCB`** (nunca branco frio).
- **Modo Claro (`78–92%` lum):** Papel creme `#FBF2D1` + portal `#000002` + silhuetas `#2E3A34`.
- **Tríade Semântica Presente nos 2 Modos:** Azul Digital (`#3D53D3`/`#3C84EC`/`#3DABF3` = DMs/mensagens/palavras-chave), Vermilion (`#E45A34`/`#EB4B35` = linhas de energia/gráficos), Latão/Âmbar (`#D9B58A`/`#E49D4B` = 3D metálico/splines/flares).
- **Camadas Globais de Craft no MG:** (a) **malha fina CRT / halftone (`3–4 px`)** em 100% do MG, (b) **HUD técnico perimetral persistente** (`45-G`, `⊕×5`, `7-854`, `//////////`, `456 JK / 789 O`), (c) flare anamórfico quente no canto superior direito, (d) acabamento **chrome prata-gelo (`#5B686D → #ACC2CC`)** no CTA final.

## 4. Legendas & Tipografia
- **Talking Head:** Neo-Grotesque Medium (`Helvetica Neue / Inter`), **100% lowercase**, tracking `-0.05em`, leading `0.95`, branco `#F4F3F5`, **zero stroke e zero caixa**, fixas sobre o peito escuro (`Y = 54–62%`, 1 linha centralizada / 2 linhas alinhadas à esquerda em bloco central). Entrada palavra por palavra via **blur-to-sharp (`12px → 0`) + opacity em `4–6 frames`**.
- **MG Contrast:** **ALL-CAPS Condensada Itálica Azul (`#3C84EC`)** apenas em 1–2 palavras de virada (`MESSAGE`, `ONE MORE`).
