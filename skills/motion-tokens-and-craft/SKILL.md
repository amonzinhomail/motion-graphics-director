---
name: motion-tokens-and-craft
description: >-
  Use this skill when implementing exact HEX color palettes, CSS/GSAP/After Effects easing curves,
  timing constants, procedural backgrounds (infinite technical grids, dark crimson radial vignettes,
  dual obsidian/bone paper), tactile craft textures (halftone, CRT, stipple, halation, DoF), or
  performing final visual QA on Motion Graphics assets.
---

# Motion Tokens, Backgrounds & Tactile Craft

Biblioteca pronta de tokens de cor, curvas de movimento, receitas de background e camadas de acabamento tátil extraídas das 4 referências.

## 1. Paletas Prontas (HEX Exatos Amostrados)

### Paleta A — Editorial Storytelling (*Teal & Coral/Peach* · `Ref. 01`)
```css
--p1-night-deep: #091A22;
--p1-night-base: #121B24;
--p1-teal-dark:  #182F3D;
--p1-teal-mid:   #35636D;
--p1-teal-light: #59A397;
--p1-coral-hero: #ED5A31;
--p1-coral-rim:  #E65B34;
--p1-amber:      #DA863B;
--p1-peach-sky:  #FCD5B4;
--p1-cream-sun:  #F9E6C1;
--p1-ink-cream:  #FBF9F4;
/* Quebra controlada (apenas mixed-media): #F04BB8 (magenta) / #498BC6 (ciano) */
```

### Paleta B — Light Paper Tech Grid (`Ref. 02`)
```css
--p2-canvas-act1:  #FEFEFE;
--p2-grid-act1:    #C7C7C7; /* células 84.3px com máscara radial */
--p2-canvas-act2:  #DADADA;
--p2-grid-act2:    #C0C0C0; /* células 43.5px + vinheta lateral 12px */
--p2-ink-primary:  #191919;
--p2-ink-soft:     #212121;
--p2-accent-indigo:#220DA6;
--p2-accent-lime:  #D6FD7C;
--p2-accent-amber: #EEA229; /* halo glow: #E4CFB7 */
--p2-accent-purple:#8418CE;
--p2-accent-petrol:#215C75;
--p2-accent-target:#A6252E;
/* Gradientes de Barras (topo -> base):
   Teal: #60C2C1 -> #3F8098 | Índigo: #7769C8 -> #4A3BA6
   Rosa: #E17499 -> #B0457D | Âmbar/Coral: #EEA442 -> #DF5334 */
```

### Paleta C — Cyber-Print Dual Mode (`Ref. 03`)
```css
--p3-void:         #000001;
--p3-steel-dark:   #0A131C;
--p3-steel-mid:    #1B2A33;
--p3-paper-bone:   #FBF2D1; /* inversão extrema: lum 7.3% -> 84.4% */
--p3-ink-ivory:    #FDEDD2; /* texto sobre escuro (nunca branco frio!) */
--p3-ink-caption:  #F4F3F5; /* legendas sobre suéter preto */
--p3-ink-portal:   #000002;
--p3-blue-ui:      #3C84EC; /* variantes: #3D53D3 / #3DABF3 */
--p3-vermilion:    #E45A34; /* variante: #EB4B35 / #F27549 */
--p3-brass:        #D9B58A; /* variante: #E49D4B */
--p3-chrome-top:   #5B686D;
--p3-chrome-bot:   #ACC2CC;
```

### Paleta D — Dark Crimson Editorial (`Ref. 04`)
```css
--p4-vignette:     #120000; /* bordas: #150809 / #210000 */
--p4-crimson-base: #2D0101; /* meio-tom: #360505 / #4A0203 */
--p4-halo-center:  #732123; /* pico central: #870C11 */
--p4-ink-blush:    #FFF4F4; /* variantes: #F6E6E7 / #FFF0D7 */
--p4-halation:     #FFD2D7;
--p4-rose-muted:   #A3575B;
--p4-coral-neon:   #FF4258; /* marcações cirúrgicas / ponteiros */
--p4-amber-beam:   #B56F36; /* feixe volumétrico do microscópio */
--p4-iris-slate:   #1B242A; /* quebra fria na vinheta dos relógios */
--p4-rgb-cyan:     #4970AE;
```

---

## 2. Tokens de Easing, Timings & Cadência

```css
:root {
  --ease-hero-out:      cubic-bezier(0.16, 1, 0.3, 1);    /* Expo/Quintic Out (universal) */
  --ease-word-float:    cubic-bezier(0.22, 1, 0.36, 1);   /* Micro-float editorial */
  --ease-camera-pan:    cubic-bezier(0.76, 0, 0.24, 1);   /* Whip-pan / canvas contínuo */
  --ease-impact-settle: cubic-bezier(0.34, 1.35, 0.64, 1);/* Overshoot controlado 3-6% */

  --dur-retinal-hit: 42ms;   /* 1f @ 24fps (Impact frame / Cyan negative flash) */
  --dur-font-cycle:  100ms;  /* 3f @ 30fps por fonte */
  --dur-word-blur:   167ms;  /* 5f @ 30fps (legenda Talking Head) */
  --dur-word-float:  300ms;  /* 9f @ 30fps */
  --dur-camera-pan:  330ms;  /* 10f @ 30fps */
  --dur-film-burn:   430ms;  /* 13f @ 30fps */
  --dur-char-blur:   550ms;  /* 16f @ 30fps */
  --dur-counter:     1100ms; /* 33f @ 30fps */
}
```

- **Equivalentes GSAP:** `expo.out` / `power4.out` (hero), `power3.out` (micro-float), `expo.inOut` (camera pan), `back.out(1.2)` (overshoot sutil).
- **Posterize Time (Cadência Editorial):** Para o look *Ref. 04*, renderize a `24 fps` duplicando 1 em cada 4 frames (`18 fps` efetivos) ou aplique `Posterize Time = 18` em AE / quantize `t = Math.floor(t * 18) / 18` em animações programáticas. Para *cel animation* (`Ref. 01`), quantize a camada desenhada em `12 fps` mantendo a câmera em `24 fps`.

---

## 3. Receitas Prontas de Backgrounds & Craft (CSS / SVG)

### 3.1. Papel Milimetrado Técnico Infinito (`Ref. 02`)
```css
.bg-tech-paper {
  background-color: #DADADA;
  background-image:
    linear-gradient(#C0C0C0 1px, transparent 1px),
    linear-gradient(90deg, #C0C0C0 1px, transparent 1px);
  background-size: 44px 44px;
  background-position: center center;
  box-shadow:
    inset 14px 0 24px -14px rgba(0, 0, 0, 0.22),
    inset -14px 0 24px -14px rgba(0, 0, 0, 0.22);
}
```

### 3.2. Canvas Branco com Grid Mascarado Radial (`Ref. 02` Ato I)
```css
.bg-white-radial-grid {
  background-color: #FEFEFE;
  position: relative;
}
.bg-white-radial-grid::before {
  content: "";
  position: absolute; inset: 0;
  background-image:
    linear-gradient(#C7C7C7 1px, transparent 1px),
    linear-gradient(90deg, #C7C7C7 1px, transparent 1px);
  background-size: 84px 84px;
  background-position: center center;
  -webkit-mask-image: radial-gradient(ellipse 68% 58% at 50% 50%, #000 35%, transparent 90%);
          mask-image: radial-gradient(ellipse 68% 58% at 50% 50%, #000 35%, transparent 90%);
}
```

### 3.3. Dark Crimson Radial + Halation (`Ref. 04`)
```css
.bg-dark-crimson {
  background: radial-gradient(circle at 50% 45%, #732123 0%, #360505 46%, #120000 100%);
}
.text-crimson-halation {
  color: #FFF4F4;
  text-shadow: 0 0 18px rgba(255, 210, 215, 0.48), 0 0 4px rgba(255, 244, 244, 0.35);
}
```

### 3.4. Malha CRT / Halftone Global (`Ref. 03`)
```css
.overlay-crt-halftone {
  pointer-events: none;
  background-image: radial-gradient(rgba(0, 0, 0, 0.22) 1px, transparent 1px);
  background-size: 4px 4px;
  mix-blend-mode: multiply;
  opacity: 0.45;
}
```

### 3.5. Caixa de Seleção Vetorial Estilo Figma (`Ref. 02`)
```css
.figma-select-box {
  position: relative;
  border: 1.5px dashed #2B2B2B;
  padding: 6px 26px;
}
/* Adicione 4 spans nos cantos (top/bottom: -4px, left/right: -4px):
   width: 8px; height: 8px; border-radius: 50%; background: #1B1B1B; */
```

---

## 4. Engenharia de Rigging SVG/GSAP, Perspectiva em Paralaxe, Cloth-Wave & DoF

Receitas testadas em produção para garantir personagens articulados por código sem bugs de pivô, escala proporcional em paralaxe e foco cinematográfico.

### 4.1. Rigging Hierárquico em `(0, 0)` (Zero Membros Soltos)
Nunca rotacione um membro SVG usando `transform-origin` global. Aninhe sempre um `<g transform="translate(jointX, jointY)">` estático como pai e anime **apenas** o `<g>` filho em torno de `svgOrigin: "0 0"`:
```xml
<!-- Quadril -> Joelho -> Pé (mesmo padrão para Ombro -> Cotovelo -> Mão e Pescoço -> Cabeça) -->
<g transform="translate(-22, -192)">
  <g id="leg-l-hip">
    <path d="M-20,0 L20,0 L16,96 L-18,96 Z" fill="#1B3242" />
    <g transform="translate(-1, 94)">
      <g id="leg-l-knee">
        <path d="M-17,0 L17,0 L14,82 L-14,82 Z" fill="#172B38" />
        <!-- Sapato -->
      </g>
    </g>
  </g>
</g>
```
```js
gsap.set("#leg-l-hip", { rotation: legSwing, svgOrigin: "0 0" });
gsap.set("#leg-l-knee", { rotation: leftKnee, svgOrigin: "0 0" });
```

### 4.2. Posição + Escala em Paralaxe Sem Drift (GSAP SVG Gotcha)
Em SVG, `gsap.set(el, { x, y, scale, svgOrigin: "0 0" })` escala as coordenadas `(x, y)` na direção do canto superior esquerdo `(0, 0)` do canvas, fazendo o personagem "voar". **Sempre separe posição e escala em dois grupos aninhados** e derive a escala da linha do horizonte do solo (`yHorizon`):
```xml
<g id="char-pos">
  <g id="char-scale">
    <!-- Origem local (0, 0) = chão exatamente entre os pés -->
  </g>
</g>
```
```js
const bScale = nearScale * ((by - yHorizon) / (yNear - yHorizon));
gsap.set("#char-pos", { x: bx, y: by });
gsap.set("#char-scale", { scale: bScale, svgOrigin: "0 0" });
```

### 4.3. Cloth-Wave Determinístico Ancorado (Bandeiras & Cachecóis)
Para manter a bandeira presa exatamente ao mastro (`x0`) sem desprender, gere o `d` dinamicamente com amplitude proporcional a `u = (x - x0) / totalW` (`u = 0` no mastro ⇒ `dy = 0`):
```js
function buildWaveBand(x0, w, yTop, yBot, phase, totalW) {
  const steps = 14, topPts = [], botPts = [];
  for (let i = 0; i <= steps; i++) {
    const x = x0 + (i / steps) * w;
    const u = (x - x0) / totalW;
    const dy = Math.sin(u * Math.PI * 2.1 - phase) * (u * 8.0)
             + Math.sin(u * Math.PI * 4.2 - phase * 1.4) * (u * 1.8);
    topPts.push(`${x.toFixed(1)},${(yTop + dy).toFixed(1)}`);
    botPts.unshift(`${x.toFixed(1)},${(yBot + dy).toFixed(1)}`);
  }
  return `M${topPts.join(" L")} L${botPts.join(" L")} Z`;
}
```

### 4.4. Depth of Field (DoF) Cinematográfico por Plano Focal (Dual-Layer Mask)
Quando o personagem caminha sobre o chão ou senta num banco do próprio *plate*, sobreponha duas cópias do *plate* (base nítida + cópia com `filter: blur(...)` mascarada) para desfocar fundo/primeiro plano sem "derreter" o apoio sob o personagem:
```css
/* Plano de caminhada: céu e prédios desfocados, calçada inferior nítida */
.plate-dof-walkway {
  filter: blur(3.4px);
  -webkit-mask-image: linear-gradient(to bottom, #000 0%, #000 66%, rgba(0,0,0,0.45) 78%, transparent 91%);
          mask-image: linear-gradient(to bottom, #000 0%, #000 66%, rgba(0,0,0,0.45) 78%, transparent 91%);
}
/* Plano de objeto/banco: banco e personagens nítidos, colinas/céu/árvore em bokeh */
.plate-dof-focal-spot {
  filter: blur(4.2px);
  -webkit-mask-image: radial-gradient(ellipse 38% 26% at 50% 78%, transparent 46%, rgba(0,0,0,0.72) 76%, #000 96%);
          mask-image: radial-gradient(ellipse 38% 26% at 50% 78%, transparent 46%, rgba(0,0,0,0.72) 76%, #000 96%);
}
```
> **Filtro SVG em arbustos/bordas:** Em `<filter>` com `<feGaussianBlur>`, declare `x="-30%" y="-30%" width="160%" height="160%"` para evitar corte retangular visível nas bordas desfocadas.

### 4.5. Rig Determinístico via Timeline Proxy (100% Frame-Exact)
Dirija caminhada, piscadas (`Math.exp(-Math.pow((t - tBlink) / 0.065, 2))`), pupilas, sobrancelhas, morphs de boca e *cloth-wave* a partir de um único proxy `{ t: 0 }` na timeline GSAP (`ease: "none"`, `onUpdate`). Nunca use `Date.now()`, `Math.random()` ou `repeat: -1`.

---

## 5. Checklist Rápido de Craft & QA
- **Materialidade:** Grão (`4–8%` overlay), halftone/stipple ou sombras direcionais (`15–25%` opacidade) ativos?
- **Profundidade & DoF:** Cenas focadas em personagens têm desfoque de fundo cinematográfico (com máscara de plano focal preservando chão/banco)?
- **Proporção & Paralaxe:** Personagens respeitam escala da linha do horizonte, pés tocam o chão e personagens sentados têm joelhos dobrados + sombras de contato?
- **Atuação & Rigging:** Zero pessoas geradas por IA, zero membros soltos, movimentos ativos de pernas, braços, cabeça, olhos/piscadas, boca e tipografia?
- **Câmera & No Dead Frame:** Câmera usa `ease-in / ease-out` suave (`power2.inOut` / `sine.inOut`) com micro-drift contínuo em `100%` da duração?
