---
name: motion-direction
description: >-
  Use this skill when planning, art-directing, storyboarding, or building a Motion Graphics video
  (9:16 Reels/Shorts/TikTok or 16:9 explainers/narratives) in HyperFrames, HTML/CSS/GSAP, Remotion,
  or After Effects. Guides archetype selection across 4 reference styles, act structure, FPS cadence,
  camera motion, non-generic transitions, parallax proportion rules, code-rigged character acting,
  and focal-plane Depth of Field.
---

# Motion Direction — Direção de Arte & Arquétipos de Movimento

Use esta skill para definir a arquitetura completa de um vídeo de Motion Graphics antes de escrever código ou montar composições.

## Passo 1: Escolher o Arquétipo Base

Selecione o arquétipo que melhor casa com o objetivo narrativo e abra **apenas** o arquivo de referência correspondente (progressive disclosure):

| Arquétipo | Melhor Uso | Cadência FPS | Polaridade | Referência Detalhada |
| :--- | :--- | :---: | :---: | :--- |
| **1. Editorial 2D Storytelling (*Lineless*)** | Histórias de marca, biografias, curtas narrativos emotivos | `24 fps` base + `12 fps (on 2s)` seletivo | Dinâmica (`Y 36→185`) | [archetype-01-editorial-2d.md](./references/archetype-01-editorial-2d.md) |
| **2. Editorial Grid Kinetic Explainer** | Educativos, dados/estatísticas, frameworks, reels conceituais | `29.97 / 30 fps` fluido | **100% Light Paper** (`#FEFEFE` / `#DADADA`) | [archetype-02-grid-explainer.md](./references/archetype-02-grid-explainer.md) |
| **3. Cyber-Print Dual Mode + Talking Head** | Hooks de retenção extrema + vídeos de autoridade com rosto + CTA | `30 fps` fluido | **Dual Extremo** (Dark `1–8%` ↔ Cream `78–92%`) | [archetype-03-cyber-print-dual.md](./references/archetype-03-cyber-print-dual.md) |
| **4. Dark Crimson Mixed-Media Collage** | Documentários curtos, ensaios críticos, estética editorial sombria | **`18 fps` efetivos** (container `24 fps`) | **100% Dark Low-Key** (`#120000→#732123`) | [archetype-04-dark-crimson-collage.md](./references/archetype-04-dark-crimson-collage.md) |

> **Fusão Híbrida:** Você pode combinar arquétipos (ex.: estrutura de retenção do Arquétipo 3 + paleta *Light Paper* do Arquétipo 2), desde que mantenha **uma única disciplina cromática (85/10/5)** e **uma única cadência de FPS** coerente.

## Passo 2: Estruturar Macro-Ritmo e Retenção

- **Curva de Duração de Planos (Short-Form 15–40s):**
  - **Hook (`0–3s`):** Planos rápidos (`1.1–1.5s`) com estímulo visual imediato (expansão geométrica, *font-cycle* de 3f, câmera em Z com DoF ou rasgo facial).
  - **Desenvolvimento (`3–25s`):** Planos médios (`2.2–3.9s`) com novos *beats* visuais/tipográficos a cada `0.65–1.10s` para absorção de dados/argumentos.
  - **Fechamento / CTA (`2–4s` finais):** Corte ou pan contínuo para quadro limpo com alto espaço negativo (`SKILLS` + alvo 3D; moldura preta `67%` + `"2025"` quebrando a borda; ou pan lateral para badges/URL).
- **Curva Narrativa Longa (60–120s, Arquétipo 1):**
  - Mediana de `~3.0s` por plano (`2.3–6.0s`), reservando 1 plano-clímax contemplativo longo (`8–11s`) e sequências de montagem acelerada (`0.6–1.3s`) para contraste dramático.

## Passo 3: Escolher Transições (ZERO Crossfade Genérico)

Mapeie cada troca de cena para uma das **6 famílias validadas**:
1. **Canvas Infinito 2.5D (Camera Pan / Whip-Pan):** `9–12 frames` (`0.30–0.40s`), `cubic-bezier(0.76, 0, 0.24, 1)` sobre grid ou espaço compartilhado.
2. **Match Cut Geométrico / Match-Dot:** Preserva um traço/polilinha ou ponto central exato ao inverter luminância ou trocar de objeto.
3. **Transição Diegética:** Flash de câmera → bokeh; reflexo em lentes → órbita 180°; linha sinusoidal rasgando um retrato.
4. **Micro-Choque Retiniano (`1–2 frames`):** *Impact frame* branco `#FFFFFF` (1f), **Flash Negativo Ciano Invertido** (1f, `41.7ms` @ 24fps), *Punch-Zoom* `2.5×` (2f), ou flash de exposição (1f) sincronizado a clique/batida.
5. **Film Burn / Light Leak Analógico (`10–15 frames`):** Overlay real de película 16mm/35mm em `Screen`/`Add` para conectar MG ↔ Talking Head ou esconder *jump cuts*.
6. **Hard Cut Seco no Beat Vocal:** Corte instantâneo na sílaba tônica, opcionalmente deixando `2–4 frames` de canvas limpo para respiro.

## Passo 4: Direção de Cenários, Personagens por Código, Paralaxe & DoF

1. **Separação Estrita Cenário (Asset) vs Personagem (Código) & Cenários Únicos Evolutivos:**
   - Mapeie apenas os locais reais do roteiro e crie **um cenário único e distinto para cada local** (principal, secundário, anexo/plantação, externa — mesma estética, mas layout e detalhes próprios; nunca reutilize o mesmo cenário para lugares diferentes).
   - **Estado Vivo do Cenário & Explicações Sem Infográficos:** Versione os elementos do mesmo cenário conforme a linha do tempo da história (ex.: prateleiras vazias no início → suprimentos do fundo falso adicionados → estante de plantação montada), para o ambiente evoluir junto com a narração. Em narrativas (Arquétipo 01), **ilustre as explicações do narrador diretamente nos cenários com atuação dos personagens e props** em vez de cortar para telas de infográficos de grade cheias de caixas.
   - Gere ou ilustre *plates* limpos **apenas com cenários e objetos de fundo** (sem pessoas congeladas), mantendo **todos os personagens, props dinâmicos e tipografia em código otimizado** (SVG hierárquico + GSAP/JS) com movimento real de **pernas, joelhos, braços, cotovelos, cabeça, olhos/pupilas, piscadas, sobrancelhas, boca e expressões**.
2. **Auditoria de Geometria, Altura Humana & Proporção em Paralaxe (Obrigatória antes de animar):**
   - Use portas, bancadas, prateleiras e tetos do cenário como régua para calibrar o tamanho do personagem: **um adulto em cena interna deve ter `~75%–85%` da altura de uma porta padrão**, nunca minúsculo num cômodo pequeno nem maior que a estrutura.
   - Aplique escala linear em perspectiva: quanto mais perto da câmera (maior `y` no solo), maior o personagem; ao caminhar para o fundo da cena, reduza a escala continuamente via `scale(y) ∝ (y - y_horizon)`.
   - Valide poses funcionais em **múltiplos instantes da cena (início, meio e fim)** com snapshots antes do render final:
     - *Caminhada:* pés sempre tocando o solo transitável (nunca atravessando/subindo cercas ou flutuando).
     - *Sentado:* quadril apoiado no assento, coxas projetadas à frente, joelhos dobrados sobre a borda frontal, canelas descendo até o chão (ou balançando se personagem pequeno) e sombras de contato na mobília e no solo.
     - *Tecidos/Bandeiras:* deformação *cloth-wave* presa com amplitude zero na haste/pescoço.
3. **Câmera Suave & Depth of Field (DoF) Cinematográfico:**
   - Todo movimento de câmera (*push-in*, *pan*, paralaxe) usa curvas suaves **`ease-in / ease-out`** (`power2.inOut` / `sine.inOut`).
   - Em cenas com foco em personagem ou objeto-herói, desfoque o fundo (`2,5–5,5 px`) preservando o plano de apoio (chão/banco) nítido por meio de DoF em duas camadas mascaradas (receita exata em `motion-tokens-and-craft`).

## Passo 5: Complementar com Tipografia, Tokens e Fluxo de Áudio

- Para configurar legendas, fontes e animações de texto, carregue a skill `kinetic-subtitles`.
- Para aplicar paletas HEX exatas, `cubic-bezier`, receitas CSS/SVG de backgrounds, rigging articulado em `(0, 0)`, *cloth-wave* e DoF por zona de foco, carregue a skill `motion-tokens-and-craft`.
- **Fluxo de Voz/Narração:** Não gere voz por conta própria. Entregue o texto completo da narração/falas **sem cortes e sem marcações técnicas**, informe **quantas e quais vozes** precisam ser geradas e **aguarde o arquivo de áudio do usuário** para sincronizar e montar o vídeo.
