# Motion Graphics Director (`motion-graphics-director`) — v1.1.0

Plugin de direção de arte, engenharia de movimento, rigging articulado por código, sistemas cromáticos e tipografia editorial para produção de Motion Graphics de alto padrão (After Effects, HyperFrames, HTML/CSS/GSAP, Remotion).

Todo o conhecimento contido neste plugin foi destilado de análise forense frame a frame dos 4 arquétipos de referência do projeto `e:\MotionGraphics` e refinado com padrões de engenharia de produção:

1. **Editorial 2D Storytelling (*Lineless Mid-Century*)** — Paleta *Teal & Coral/Peach*, cadência híbrida `24 fps` + `12 fps (on 2s)`, texturas *stipple/risograph*, personagens articulados por código e tipografia 100% diegética em Z-depth.
2. **Editorial Grid Kinetic Explainer (*Light Paper*)** — Canvas `#FEFEFE`/`#DADADA` com grid técnico infinito (`43,5 px`), dupla *Editorial Serif Italic + Bold Sans*, ciclo de 4 fontes a `3f`, *blur-to-sharp* por caractere e caixas de seleção tracejadas estilo Figma.
3. **Cyber-Print Dual Mode + Talking Head** — Alternância extrema Dark Obsidian (`1–8%` lum) ↔ Warm Bone Paper (`#FBF2D1`, `78–92%` lum) com *match cut* geométrico, malha CRT/halftone, HUD técnico, *film burns* 16mm e legendas *lowercase* *blur-to-sharp*.
4. **Dark Crimson Mixed-Media Collage** — Cadência efetiva de `18 fps` em entrega `24 fps`, fundo radial sangue-de-boi (`#120000→#732123`), 4 sistemas de halftone/mezzotint, flashes negativos ciano de 1 frame e monotipografia Display Serif Art Nouveau com *halation*.

## Novidades da v1.1.0

- **Personagens 100% Articulados por Código (Zero IA para Pessoas):** Assets gerados por IA são restritos a cenários e objetos de fundo limpos; personagens têm atuação completa por código (pernas, joelhos, braços, cotovelos, cabeça, pupilas, piscadas, sobrancelhas, boca e expressões).
- **Proporção & Perspectiva em Paralaxe:** Lei linear pela linha do horizonte (`scale(y) ∝ (y - y_horizon)`), medição prévia com grid de coordenadas, separação obrigatória `<g id="pos">` / `<g id="scale">` no GSAP SVG e anatomia sentada fiel (joelhos dobrados na borda + sombras de contato).
- **DoF Cinematográfico por Plano Focal & Cloth-Wave Ancorado:** Receitas prontas de desfoque em duas camadas mascaradas (vertical para caminhos, radial para bancos/objetos) e ondas de tecido com amplitude zero no ponto de fixação.
- **Auditoria Multi-Frame (10 Dimensões):** Subagente `motion-qa-reviewer` atualizado para checar início, meio e fim de cada cena.

## Componentes do Bundle

- **Regras sempre ativas (`rules/AGENTS.md`):** 10 princípios universais (No Dead Frame, zero crossfade genérico, câmeras `ease-in/ease-out`, disciplina cromática 85/10/5, manifesto anti-clickbait, Safe Zones 9:16, personagens 100% por código, proporção/paralaxe fiel e DoF por plano focal).
- **Skills sob demanda (`skills/`):**
  - `motion-direction` — Seleção de arquétipo, estrutura de atos, transições, direção de cenários/personagens em paralaxe e referências forenses completas dos 4 estilos.
  - `kinetic-subtitles` — Os 4 sistemas de legendas/tipografia editorial e biblioteca de 8 animações tipográficas com timings exatos.
  - `motion-tokens-and-craft` — Paletas HEX prontas, curvas `cubic-bezier`, receitas CSS/SVG de backgrounds, rigging hierárquico `(0, 0)`, escala paralaxe sem drift, *cloth-wave* ancorado, DoF por plano focal e checklist de QA.
- **Subagente (`agents/motion-qa-reviewer.md`):** Revisor forense multi-frame de 10 dimensões para auditar renders, contact sheets e código de animação.

## Módulo Isolado de TTS Multi-Voz (`tts/`)

- **Registro de vozes:** `tts/voices/registry.json` mapeia cada `speaker` para engine (`mock` / `local` / `cloud`), áudio de referência `.wav`, idioma (`pt`), velocidade e `voice_id` opcional.
- **Adaptador desacoplado:** `tts/adapter.py` expõe `generateSpeech(speaker, text, outputPath, mode)` com suporte a `"mock"`, `"local"` (`http://127.0.0.1:8765/generate`) e `"cloud"` (ElevenLabs / Azure via `tts/.env`).
- **Lote + Manifesto:** `python tts/batch.py --script tts/sample_script.json --out tts/output_audio --mode mock` gera os `.wav` em `48 kHz`, reaproveita cache e salva `manifest.json` com as durações exatas.
- **UI mínima:** `python tts/server.py` (abre `http://127.0.0.1:8780`) para testar 1 voz, gerar em lote e acompanhar o status (`pendente` / `gerando` / `concluído` / `erro`).
