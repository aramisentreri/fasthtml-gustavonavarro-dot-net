---
title: Intro to CDMA
date: 2026-12-31
summary: Code Division Multiple Access from first principles — transcribed talk slides (part 1).
slug: intro-to-cdma
---

Many moons ago, when I was working at Reach Power, I looked for inspiration for power delivery optimization 
algorithms from wherever I could find. One of these sources were the many techniques used in wireless communication 
to connect multiple users to a cell tower (MIMO, beamforming, etc.). While reading some of that theory, I ran into this neat mathematical idea to encode information for multiple users on a single channel using something called a "spreading sequence". I thought it was aso cute that I dedicated a "lunch-and-learn" session to give a whiteboard colloquium. These are the notes from that talk.   
<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 01</span></div>
  <figure><img src="/intro_to_cdma/slide-01.jpg" alt="Title slide: Intro to CDMA"></figure>
</div>

**Intro to CDMA\*** (part 1/?)

by Gustavo Navarro

\* Code Division Multiple Access
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 02</span></div>
  <figure><img src="/intro_to_cdma/slide-02.jpg" alt="The three multiple-access schemes"></figure>
</div>

In telecommunications, if you want to send data from users to <del>multiple</del> receivers you have:

1. TDMA :: Time Division Multiple Access
2. FDMA :: Frequency Division Multiple Access
3. **Code Division Multiple Access**
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 03</span></div>
  <figure><img src="/intro_to_cdma/slide-03.jpg" alt="Diagram: two users' signals spread, summed on the channel, and split to receivers"></figure>
</div>

<figure class="diagram">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 520" role="img" aria-label="User 1 and User 2 data and spreading signals combine on the channel and go to receivers 1 and 2"><g font-family="'IBM Plex Mono', monospace" fill="#2A2724"><text x="70" y="44" font-size="16">User 1</text><line x1="62" y1="95" x2="250" y2="95" stroke="#9A958A" stroke-width="1.5"/><line x1="80" y1="58" x2="80" y2="132" stroke="#9A958A" stroke-width="1.5"/><text x="62" y="74" font-size="12" fill="#6B655C" text-anchor="end">1</text><text x="62" y="100" font-size="12" fill="#6B655C" text-anchor="end">0</text><text x="58" y="126" font-size="12" fill="#6B655C" text-anchor="end">-1</text><polyline points="80,70 118,70 118,120 156,120 156,70 194,70 194,120 232,120" fill="none" stroke="#B85C38" stroke-width="2.5"/><text x="70" y="172" font-size="14" fill="#6B655C">spreading signal · user 1</text><line x1="62" y1="210" x2="250" y2="210" stroke="#9A958A" stroke-width="1.5"/><polyline points="80,192 96,192 96,228 112,228 112,192 128,192 128,228 144,228 144,192 160,192 160,228 176,228 176,192 192,192 192,228 208,228 208,192 224,192" fill="none" stroke="#4D6240" stroke-width="2.5"/><text x="70" y="282" font-size="16">User 2</text><line x1="62" y1="330" x2="250" y2="330" stroke="#9A958A" stroke-width="1.5"/><line x1="80" y1="295" x2="80" y2="365" stroke="#9A958A" stroke-width="1.5"/><polyline points="80,305 156,305 156,355 194,355 194,305 232,305" fill="none" stroke="#B85C38" stroke-width="2.5"/><text x="340" y="70" font-size="15" fill="#6B655C">channel</text><path d="M262 110 q10 -11 20 0 t20 0 t20 0 h18" fill="none" stroke="#2A2724" stroke-width="2"/><polygon points="342 110 331 105 331 115" fill="#2A2724"/><path d="M262 345 q10 -11 20 0 t20 0 t20 0 h18" fill="none" stroke="#2A2724" stroke-width="2"/><polygon points="342 345 331 340 331 350" fill="#2A2724"/><path d="M360 110 H470 V214" fill="none" stroke="#9A958A" stroke-width="1.5"/><path d="M360 345 H470 V250" fill="none" stroke="#9A958A" stroke-width="1.5"/><circle cx="470" cy="232" r="17" fill="none" stroke="#2A2724" stroke-width="2.5"/><text x="470" y="239" font-size="20" text-anchor="middle">+</text><path d="M487 232 H560" fill="none" stroke="#2A2724" stroke-width="2"/><polygon points="560 232 549 227 549 237" fill="#2A2724"/><line x1="585" y1="140" x2="585" y2="330" stroke="#9A958A" stroke-width="1.5"/><path d="M585 160 H636" fill="none" stroke="#9A958A" stroke-width="1.5"/><polygon points="636 160 625 155 625 165" fill="#9A958A"/><path d="M585 320 H636" fill="none" stroke="#9A958A" stroke-width="1.5"/><polygon points="636 320 625 315 625 325" fill="#9A958A"/><text x="645" y="150" font-size="16">receiver 1</text><text x="645" y="176" font-size="13" fill="#6B655C">sum + weights + noise</text><text x="645" y="314" font-size="13" fill="#6B655C">sum</text><text x="645" y="336" font-size="16">receiver 2</text></g></svg>
</figure>
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 04</span></div>
  <figure><img src="/intro_to_cdma/slide-04.jpg" alt="Block diagram: each user's data times its spreading signal, through the channel, summed"></figure>
</div>

<figure class="diagram">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 360" role="img" aria-label="Each user's signal is multiplied by its spreading signal, sent through the channel, and summed"><g font-family="'IBM Plex Mono', monospace" fill="#2A2724"><text x="24" y="66" font-size="17">Signal User 1  b<tspan baseline-shift="super" font-size="11">1</tspan>(t)</text><text x="24" y="98" font-size="15" fill="#6B655C">spreading signal  a<tspan baseline-shift="sub" font-size="11">1</tspan>(t)</text><path d="M300 66 H332 V78 H351" fill="none" stroke="#5C5853" stroke-width="2"/><path d="M300 92 H332 V86 H351" fill="none" stroke="#5C5853" stroke-width="2"/><circle cx="368" cy="82" r="15" fill="none" stroke="#2A2724" stroke-width="2"/><text x="368" y="88" text-anchor="middle" font-size="16">×</text><path d="M384 82 h12 q8 -10 16 0 t16 0 t16 0 h12" fill="none" stroke="#2A2724" stroke-width="2"/><polygon points="458 82 447 77 447 87" fill="#2A2724"/><path d="M458 82 H660 V165" fill="none" stroke="#9A958A" stroke-width="1.5"/><text x="24" y="276" font-size="17">Signal User 2  b<tspan baseline-shift="super" font-size="11">2</tspan>(t)</text><text x="24" y="308" font-size="15" fill="#6B655C">spreading signal  a<tspan baseline-shift="sub" font-size="11">2</tspan>(t)</text><path d="M300 276 H332 V288 H351" fill="none" stroke="#5C5853" stroke-width="2"/><path d="M300 302 H332 V296 H351" fill="none" stroke="#5C5853" stroke-width="2"/><circle cx="368" cy="292" r="15" fill="none" stroke="#2A2724" stroke-width="2"/><text x="368" y="298" text-anchor="middle" font-size="16">×</text><path d="M384 292 h12 q8 -10 16 0 t16 0 t16 0 h12" fill="none" stroke="#2A2724" stroke-width="2"/><polygon points="458 292 447 287 447 297" fill="#2A2724"/><path d="M458 292 H660 V199" fill="none" stroke="#9A958A" stroke-width="1.5"/><circle cx="660" cy="182" r="17" fill="none" stroke="#2A2724" stroke-width="2.5"/><text x="660" y="189" text-anchor="middle" font-size="20">+</text></g></svg>
</figure>
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 05</span></div>
  <figure><img src="/intro_to_cdma/slide-05.jpg" alt="Simplified case: one user, one receiver"></figure>
</div>

Simplified case of 1 user sending data to 1 receiver

(to demonstrate the math)
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 06</span></div>
  <figure><img src="/intro_to_cdma/slide-06.jpg" alt="Data signal as a sum of shifted unit pulses"></figure>
</div>

1 user, $b$ data:

$$ b(t) = \sum_j b_j\, \Psi\!\left(\frac{t - jT_s}{T_s}\right) $$

$\Psi(t/T)$ — a step function (unit pulse), equal to $1$ on $[0, T]$.

shifted: $\Psi\!\left(\dfrac{t - 4T_s}{T_s}\right)$

<figure class="diagram">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img" aria-label="The unit pulse on 0 to T, and the same pulse shifted to 4Ts to 5Ts"><g font-family="'IBM Plex Mono', monospace" fill="#2A2724"><text x="60" y="40" font-size="14" fill="#6B655C">Ψ(t/T)</text><rect x="90" y="110" width="150" height="130" fill="#B85C38" opacity="0.16"/><line x1="60" y1="240" x2="330" y2="240" stroke="#9A958A" stroke-width="1.5"/><line x1="90" y1="80" x2="90" y2="255" stroke="#9A958A" stroke-width="1.5"/><path d="M90 110 H240 V240" fill="none" stroke="#B85C38" stroke-width="2.5"/><text x="83" y="114" text-anchor="end" font-size="13" fill="#6B655C">1</text><text x="90" y="262" text-anchor="middle" font-size="13" fill="#6B655C">0</text><text x="240" y="262" text-anchor="middle" font-size="13" fill="#6B655C">T</text><text x="420" y="40" font-size="14" fill="#6B655C">shifted</text><rect x="648" y="120" width="52" height="120" fill="#4D6240" opacity="0.16"/><line x1="420" y1="240" x2="742" y2="240" stroke="#9A958A" stroke-width="1.5"/><line x1="440" y1="90" x2="440" y2="255" stroke="#9A958A" stroke-width="1.5"/><path d="M648 240 V120 H700 V240" fill="none" stroke="#4D6240" stroke-width="2.5"/><text x="642" y="116" text-anchor="end" font-size="13" fill="#6B655C">1</text><g font-size="12" fill="#6B655C" text-anchor="middle"><line x1="492" y1="236" x2="492" y2="244" stroke="#9A958A" stroke-width="1.5"/><text x="492" y="262">Ts</text><line x1="544" y1="236" x2="544" y2="244" stroke="#9A958A" stroke-width="1.5"/><text x="544" y="262">2Ts</text><line x1="596" y1="236" x2="596" y2="244" stroke="#9A958A" stroke-width="1.5"/><text x="596" y="262">3Ts</text><line x1="648" y1="236" x2="648" y2="244" stroke="#9A958A" stroke-width="1.5"/><text x="648" y="262">4Ts</text><line x1="700" y1="236" x2="700" y2="244" stroke="#9A958A" stroke-width="1.5"/><text x="700" y="262">5Ts</text></g></g></svg>
</figure>
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 07</span></div>
  <figure><img src="/intro_to_cdma/slide-07.jpg" alt="Spreading sequence, transmitted signal, and received signal"></figure>
</div>

Spreading sequence:

$$ a(t) = \sum_{j=-\infty}^{\infty}\ \sum_{i=0}^{M-1} a_i\, \Psi\!\left(\frac{t - (i + jM)T_c}{T_c}\right) $$

$T_c$ := chip period &nbsp; · &nbsp; $M$ := # of symbols

We are going to multiply the data with this spreading sequence and with the carrier wave to create a new signal $S(t)$:

$$ S(t) = b(t)\, a(t)\, \cos(Wt) $$

send through channel:

$$ r(t) = A\, S(t) + n(t) $$

$r(t)$ = received signal &nbsp; · &nbsp; $n(t)$ = noise
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 08</span></div>
  <figure><img src="/intro_to_cdma/slide-08.jpg" alt="Correlating the received signal to recover a bit estimate"></figure>
</div>

$$ r(t) = A\, a(t)\, b(t)\cos Wt + n(t) $$

**goal:** do some computation on $r(t)$ and recover an estimate of $b_j$.

$$ Z_j = \int_{jT_s}^{(j+1)T_s} r(t)\, a^*(t)\cos(Wt)\, dt $$

$$ Z_j = \int A\, a(t)\, b(t)\cos^2 Wt\; a^*(t) \;+\; \underbrace{\int n(t)\, a^*(t)\cos(Wt)}_{\eta} $$

assume $a(t)\, a^*(t) = 1$:

$$ Z_j = A \int_{jT}^{(j+1)T} b(t)\cos^2 Wt \;+\; \eta $$
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 09</span></div>
  <figure><img src="/intro_to_cdma/slide-09.jpg" alt="Only the matching pulse survives the integral"></figure>
</div>

$$ b(t) = \sum_j b_j\, \Psi\!\left(\frac{t - jT_s}{T_s}\right) $$

$$ \Rightarrow\ Z_j = A \int_{jT_s}^{(j+1)T_s} \sum_i b_i\, \Psi\!\left(\frac{t - iT_s}{T_s}\right)\cos^2 Wt \;+\; \eta $$

when is this non zero?

$$ Z_j = A \int_{jT_s}^{(j+1)T_s} b_j\, \cos^2 Wt \;+\; \eta $$
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 10</span></div>
  <figure><img src="/intro_to_cdma/slide-10.jpg" alt="Evaluating the integral; Zj is an estimate of bj"></figure>
</div>

$$ \int \cos^2 x\, dx = \tfrac{1}{2}\left(x + \sin 2x\right) $$

$$ Z_j = A\,b_j\left(\frac{T_s}{2} + \frac{1}{4W}\big(\sin(2W(j+1)T_s) - \sin(2W\,j\,T_s)\big)\right) + \eta $$

Assume $W \gg \dfrac{1}{T}$ &nbsp; (a typical assumption)

$$ Z_j = A\,b_j\frac{T_s}{2} \;+\; \underbrace{\frac{1/T_s}{2W}(\dots)}_{\text{small}} \;+\; \eta_j $$

<div class="keyeq" markdown="1">
$\therefore\ Z_j$ is an estimate of $b_j$ !!
</div>
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 11</span></div>
  <figure><img src="/intro_to_cdma/slide-11.jpg" alt="So how is this useful?"></figure>
</div>

**So how is this useful?**

We can extend this procedure to multiple users and receivers!

Suppose you have 2 users transmitting data on the same channel…
</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 12</span></div>
  <figure><img src="/intro_to_cdma/slide-12.jpg" alt="Two users with orthogonal spreading sequences, recovered at two receivers"></figure>
</div>

<figure class="diagram">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 380" role="img" aria-label="Two users with orthogonal spreading sequences, each recovered at its receiver"><g font-family="'IBM Plex Mono', monospace" fill="#2A2724"><text x="24" y="70" font-size="16">User 1</text><text x="150" y="70" font-size="16">b<tspan baseline-shift="sub" font-size="11">1</tspan>(t)</text><text x="150" y="100" font-size="16">a<tspan baseline-shift="sub" font-size="11">1</tspan>(t)</text><text x="24" y="300" font-size="16">User 2</text><text x="150" y="300" font-size="16">b<tspan baseline-shift="sub" font-size="11">2</tspan>(t)</text><text x="150" y="330" font-size="16">a<tspan baseline-shift="sub" font-size="11">2</tspan>(t)</text><path d="M230 85 H280 V190 H300" fill="none" stroke="#9A958A" stroke-width="1.5"/><path d="M230 315 H280 V190" fill="none" stroke="#9A958A" stroke-width="1.5"/><text x="312" y="150" font-size="15" fill="#B85C38">Spreading Sequences</text><text x="312" y="182" font-size="14" fill="#6B655C">choose them so that</text><text x="312" y="212" font-size="16">∫ a<tspan baseline-shift="sub" font-size="11">1</tspan> a<tspan baseline-shift="sub" font-size="11">2</tspan><tspan baseline-shift="super" font-size="11">*</tspan> = 0</text><text x="312" y="238" font-size="14" fill="#B85C38">( orthogonal )</text><path d="M560 190 H590 V90 H612" fill="none" stroke="#9A958A" stroke-width="1.5"/><polygon points="612 90 601 85 601 95" fill="#9A958A"/><path d="M560 190 H590 V300 H612" fill="none" stroke="#9A958A" stroke-width="1.5"/><polygon points="612 300 601 295 601 305" fill="#9A958A"/><text x="620" y="72" font-size="16">Receiver 1 (a<tspan baseline-shift="sub" font-size="11">1</tspan>)</text><text x="636" y="104" font-size="15" fill="#6B655C">→ Z<tspan baseline-shift="sub" font-size="11">1</tspan> → recover b<tspan baseline-shift="sub" font-size="11">1</tspan></text><text x="620" y="302" font-size="16">Receiver 2 (a<tspan baseline-shift="sub" font-size="11">2</tspan>)</text><text x="636" y="334" font-size="15" fill="#6B655C">→ Z<tspan baseline-shift="sub" font-size="11">2</tspan> → recover b<tspan baseline-shift="sub" font-size="11">2</tspan></text></g></svg>
</figure>
</section>
