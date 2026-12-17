---
name: kinetic-subtitles
description: >-
  Use this skill when designing, styling, or animating subtitles, captions, or kinetic typography
  for Motion Graphics and short-form vertical videos (9:16). Provides 4 anti-clickbait editorial
  caption systems and 8 frame-accurate text animation recipes (blur-to-sharp, micro-float,
  3-frame font-cycle, Figma selection boxes, Z-depth DoF, exponential counters).
---

# Kinetic Subtitles & Editorial Typography

Esta skill substitui legendas genéricas de clickbait (texto amarelo/verde com contorno preto grosso e emojis no rodapé) por **4 sistemas editoriais comprovados** e **8 receitas exatas de animação tipográfica**.

## 1. Os 4 Sistemas de Legendas / Tipografia

### Sistema A — Legendas Minimalistas *Lowercase* para Talking Head (`Ref. 03`)
Ideal para vídeos de autoridade com rosto em câmera (fundo ou roupa escura).
- **Família:** Neo-Grotesque limpa (*Helvetica Neue / Neue Haas Grotesk / Inter / SF Pro Display*), peso `500–600`.
- **Geometria:** `text-transform: lowercase` (100% minúsculas), `letter-spacing: -0.04em` a `-0.06em`, `line-height: 0.92–1.00`.
- **Visual:** `#F4F3F5`, **zero stroke**, **zero caixa/pill**, **zero troca de cor por palavra**, sombra quase imperceptível.
- **Posição & Alinhamento:** Fixas na zona do peito (`Y = 54%–62%`). Blocos de 1 linha são **centralizados**; blocos de 2 linhas são **alinhados à esquerda dentro de um container centralizado** (`X ≈ 28%–33%`).
- **Cadência:** Troca de bloco a cada `1.0–1.8s`; entrada palavra por palavra com `blurWordCaption` (`4–6 frames` / `130–200ms`).
- **Ênfase de Virada (no MG):** Reservar **ALL CAPS + Ultra-Condensada Itálica Azul (`#3C84EC`)** para 1–2 palavras-chave e **Condensada Metálica Prata-Gelo (`#5B686D → #ACC2CC`)** quebrando a moldura no CTA final.

### Sistema B — *Editorial Serif Italic + Bold Sans Pairing* (`Ref. 02`)
Ideal para explainers educativos, dados, listas e frameworks sobre fundo claro (`#FEFEFE`/`#DADADA`).
- **Par Obrigatório:**
  - *Voz Narrativa Base:* **Editorial Serif Italic** de alto contraste (*Instrument Serif Italic / Playfair Display Italic / Newsreader Italic*), tracking `-0.02em`, leading `1.05`.
  - *Âncoras & Números:* **Neo-Grotesque Bold/ExtraBold** (*Inter / Plus Jakarta Sans*), tracking `-0.04em`, leading `0.95`.
  - *Clímax Conceitual:* **Ultra-Condensed Black** (*Anton / Druk Condensed*), leading `0.88`, preenchida com gradiente metálico (`#000000 → #8B8B8B`), ~3× maior que o corpo.
- **Casing Estratégico:** *Mixed Editorial Case* (iniciais maiúsculas em palavras conceituais no meio da frase: `"Your Brain Makes over"`, `"Smart decisions aren't Luck"`). `ALL CAPS` reservado **exclusivamente** para a última palavra de impacto (`SKILLS`).
- **Alinhamento & Edição de Copy:** Alinhamento editorial à esquerda (`12%–22%` de margem). **Omita conectivos secundários** quando necessário para simetria visual (ex.: narração `"and more effective"` → tela `"Effective"`).
- **5 Dispositivos de Ênfase (nunca só negrito):** (1) card cromático sólido, (2) troca de família + cor, (3) salto 3× de escala + gradiente, (4) halo radial luminoso em números, (5) caixas tracejadas de seleção estilo Figma.

### Sistema C — Monotipografia Display Editorial por Palavras-Âncora (`Ref. 04`)
Ideal para documentários curtos, ensaios críticos e colagens *mixed-media* sombrias.
- **Zero legendas de rodapé.** Sintetize a fala apenas em substantivos/frases de impacto integrados ao layout ao redor dos objetos.
- **Família Única:** **Display Serif Condensada de Alto Contraste** com serifas em cunha côncava / terminais Art Nouveau (*Magilio / Roslindale Condensed / Boska / TAN Mon Cheri*).
- **Escala Dramática (em canvas `720×1280`):**
  - *Hero Words:* `110–185 px` (ocupando `50%–85%` da largura).
  - *Supporting Words:* `32–58 px` em escadinha assimétrica (*editorial stagger*).
  - *Micro-Labels de Revista:* `18–26 px` (`2026`, `CREAMS`, `S E R U M S` com tracking aberto).
- **Acabamento:** 99% `ALL CAPS`, preenchimento marfim-blush (`#F6E6E7` / `#FFF4F4`), `stroke: 0`, **halation glow obrigatório** (`text-shadow: 0 0 18px rgba(255,210,215,0.45)`), drop shadow apenas quando sobrepõe recortes claros.

### Sistema D — Tipografia 100% Diegética em Z-Depth (`Ref. 01`)
Ideal para storytelling ilustrado e brand films onde legendas destruiriam a imersão.
- Insira datas, títulos e referências **dentro do mundo da cena** (atrás de prédios/nuvens em Z-depth, em placas, pôsteres na parede, cartelas projetadas ou reflexos em lentes), usando *stagger* suave (`0.25–0.30s` por caractere) sem *bounce*.

---

## 2. Biblioteca de 8 Animações Tipográficas (Parâmetros Exatos)

| Nome da Animação | Duração (30fps) | Curva / Mecânica | Uso Recomendado |
| :--- | :---: | :--- | :--- |
| **`blurWordCaption`** | `4–6 f` (`133–200ms`) | `filter: blur(12px) → blur(0px)` + `opacity: 0 → 1` por palavra | Legendas limpas sobre Talking Head (`Ref. 03`) |
| **`blurSharpPerChar`** | `14–21 f` (`470–700ms`) | Varredura esq→dir por caractere (`blur 28–36px → 0`, `opacity 0 → 1`, range smooth ~25%) | Palavras-chave e títulos de destaque (`Ref. 02`, `Ref. 03`) |
| **`editorialMicroFloat`** | `8–10 f` (`270–330ms`) | `translateY(+10px → 0)` + `opacity: 0 → 1`, `cubic-bezier(0.22, 1, 0.36, 1)` | Fluxo narrativo em Serif Italic (`Ref. 02`) |
| **`fontCycleFlash`** | `12 f` (`400ms` total) | 4 fontes contrastantes com `steps(1)`, segurando **exatamente `3f` (`100ms` / 10 Hz)** cada | Micro-ponte de energia imediatamente antes de hard cut (`Ref. 02`) |
| **`selectionBoxPop`** | `1 f` pop + `9 f` expand | Caixa `1.5px dashed #2B2B2B` + 4 bolinhas `8px` nos vértices; `opacity 0→1` em `1f` + largura expande `~24px` (`ease-out`) | Listas estruturadas de 3 benefícios (`Faster / Sharper / Effective`) |
| **`zDepthDoFStack`** | Contínuo (`2–4s`) | Camadas em Z escalonadas; câmera avança enquanto palavras anteriores recuam e recebem `Camera Lens Blur` | Hooks 2.5D sombrios (`Ref. 03`) |
| **`expoCounter`** | `33 f` (`1.10s`) | Interpolação `easeOutQuart` (`1 - (1 - t)^4`): >80% do valor na 1ª metade, desaceleração precisa nos dígitos finais | Estatísticas/anos (`0 → 35,000`, `1153 → 1941`) |
| **`arcScatter` / `typewriter`** | `10–14 f` | Letras dispersas em arco radial (`TREATMENTS`) ou revelação caractere a caractere (`EARNEDITS.COM`) | Clímax de colagem e URLs de CTA (`Ref. 04`) |

## 3. Regras de Safe Zone (9:16 Vertical — `720×1280` ou `1080×1920`)
- **Faixa Vertical Nobre:** `Y = 30% a 68%` (evita UI superior e legendas/descrição inferiores).
- **Margens Laterais Seguras:** Mínimo `12%` à direita (botões de curtir/comentar/compartilhar) e `12%–22%` à esquerda em layouts editoriais.
- **Alinhamento ao Áudio:** Sincronize a entrada da primeira letra/palavra exatamente no ataque da sílaba tônica (`±1 frame`), reforçando eventos gráficos (caixas, contadores, impactos) com micro-SFX táteis.
