---
title: An Intro to CDMA
date: 2026-12-30
summary: Retelling an old chalk-and-paper talk on Code Division Multiple Access — how many users share one band at once, from spreading codes to the matched-filter receiver.
slug: intro-to-cdma
---

<p class="post-lede">A few years ago I gave a talk working through <strong>CDMA</strong> — Code
Division Multiple Access — from first principles, on paper. This is me retelling
it, slide by slide: each original sheet sits at the head of its section, with the
handwriting transcribed below and the diagrams redrawn clean.</p>

> **Work in progress.** The slide images and transcriptions below are being
> ported over from the original sheets. Section **01** is a worked demo of the
> layout — it will be replaced by the real transcription. More to follow.

<!-- =====================================================================
  HOW TO ADD A SLIDE SECTION  (copy the block between the dashed lines)

  - Put the scan at:  /intro_to_cdma/slide-NN.jpg   (or .png)
  - Keep the <section ... markdown="1"> wrapper so the prose below the
    image still renders as Markdown.
  - Write math with $ ... $ (inline) and $$ ... $$ (display); it renders
    via MathJax. Underscores and asterisks inside math are safe.
  - Redraw diagrams as inline <figure class="diagram"> ... </figure>.

  ------------------------------------------------------------------------
  <section class="slide-section" markdown="1">
  <div class="slide-plate">
    <div class="slide-index"><span>Slide NN</span><span class="slide-index-title">Section title</span></div>
    <figure>
      <img src="/intro_to_cdma/slide-NN.jpg" alt="Slide NN: short description">
      <figcaption>One line of context for the slide.</figcaption>
    </figure>
  </div>

  Transcription of the handwriting goes here, kept close to the original.
  </section>
  ------------------------------------------------------------------------
===================================================================== -->

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 01</span><span class="slide-index-title">The problem</span></div>
  <figure>
    <img src="/intro_to_cdma/_placeholder-slide.svg" alt="Slide 1: many users sharing one channel">
    <figcaption>Demo plate — replace with <code>/intro_to_cdma/slide-01.jpg</code>.</figcaption>
  </figure>
</div>

Many users, one radio channel. FDMA hands each user their own *frequency* slice;
TDMA hands each a *time* slot. CDMA lets everyone transmit in the **same band at
the same time**, and separates them by assigning each a distinct *code*.

The $k$-th user sends bits $b_k \in \{-1, +1\}$. Instead of one channel per user,
every user shares the whole band — so the receiver needs a way to pull one
user back out of the sum of all of them.

</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 02</span><span class="slide-index-title">Spreading codes</span></div>
  <figure>
    <img src="/intro_to_cdma/_placeholder-slide.svg" alt="Slide 2: spreading a bit with a code">
    <figcaption>Demo plate — replace with <code>/intro_to_cdma/slide-02.jpg</code>.</figcaption>
  </figure>
</div>

Each user gets a fast code sequence $c_k(t)$ built of $\pm 1$ *chips*. One data
bit, which lasts $T_b$, is multiplied by $N$ chips, each lasting $T_c = T_b / N$.
The number $N$ is the **spreading factor**: the signal now occupies roughly $N$
times the bandwidth of the bare data.

The transmitted signal for user $k$ is the bit painted onto the code:

$$ s_k(t) = b_k \, c_k(t). $$

Spreading a narrow, tall data spectrum across a wide, low one is the whole trick
— the energy per bit is unchanged, just smeared thin:

<figure class="diagram">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 240" role="img" aria-label="A narrowband data spectrum spread into a wideband spectrum of equal area">
  <!-- left: narrowband data -->
  <line x1="40" y1="200" x2="300" y2="200" stroke="#5C5853" stroke-width="1.5"/>
  <line x1="60" y1="200" x2="60" y2="40" stroke="#5C5853" stroke-width="1.5"/>
  <rect x="150" y="70" width="60" height="130" fill="#B85C38" opacity="0.85"/>
  <text x="180" y="225" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="13" fill="#6B655C">data  b(t)</text>
  <text x="48" y="60" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="12" fill="#6B655C">P</text>
  <!-- arrow -->
  <line x1="320" y1="150" x2="420" y2="150" stroke="#9A958A" stroke-width="1.5"/>
  <polygon points="420,150 408,144 408,156" fill="#9A958A"/>
  <text x="370" y="140" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="12" fill="#4D6240">× c(t)</text>
  <!-- right: wideband spread -->
  <line x1="440" y1="200" x2="730" y2="200" stroke="#5C5853" stroke-width="1.5"/>
  <line x1="460" y1="200" x2="460" y2="40" stroke="#5C5853" stroke-width="1.5"/>
  <rect x="500" y="168" width="210" height="32" fill="#4D6240" opacity="0.8"/>
  <text x="605" y="225" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="13" fill="#6B655C">spread  s(t)</text>
  <text x="300" y="30" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="12" fill="#6B655C">same area (power) — wider band, lower level</text>
</svg>
<figcaption>Spreading: narrowband data × wideband code → wideband signal of equal power</figcaption>
</figure>

</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 03</span><span class="slide-index-title">Orthogonality</span></div>
  <figure>
    <img src="/intro_to_cdma/_placeholder-slide.svg" alt="Slide 3: codes are orthogonal">
    <figcaption>Demo plate — replace with <code>/intro_to_cdma/slide-03.jpg</code>.</figcaption>
  </figure>
</div>

The codes are chosen to be **orthogonal**: correlate a code with itself over one
bit and you get $N$; correlate two *different* codes and you get $0$.

$$ \frac{1}{T_b}\int_0^{T_b} c_i(t)\, c_j(t)\, dt =
   \begin{cases} 1 & i = j \\ 0 & i \neq j. \end{cases} $$

That single property — a code is loud against itself and silent against everyone
else — is what makes the receiver on the next slide possible.

</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 04</span><span class="slide-index-title">The receiver</span></div>
  <figure>
    <img src="/intro_to_cdma/_placeholder-slide.svg" alt="Slide 4: recovering one user from the sum">
    <figcaption>Demo plate — replace with <code>/intro_to_cdma/slide-04.jpg</code>.</figcaption>
  </figure>
</div>

Over the air, all users add up (plus noise $n(t)$):

$$ r(t) = \sum_{k=1}^{K} b_k\, c_k(t) + n(t). $$

To read user $j$, multiply the received signal by *their* code and integrate over
the bit — correlate. Every term $k \neq j$ is killed by orthogonality, and user
$j$'s own term survives:

<div class="keyeq" markdown="1">
$$ \hat{b}_j = \frac{1}{T_b}\int_0^{T_b} r(t)\, c_j(t)\, dt = b_j + \text{(noise)}. $$
</div>

Decide $\hat{b}_j > 0 \Rightarrow +1$, else $-1$. The sum of everyone else folds
down toward zero; the matched code lifts one user cleanly back out of the crowd.

</section>

<section class="slide-section" markdown="1">
<div class="slide-plate">
  <div class="slide-index"><span>Slide 05</span><span class="slide-index-title">So what</span></div>
  <figure>
    <img src="/intro_to_cdma/_placeholder-slide.svg" alt="Slide 5: why CDMA matters">
    <figcaption>Demo plate — replace with <code>/intro_to_cdma/slide-05.jpg</code>.</figcaption>
  </figure>
</div>

*More to come — I'll fill in the rest of the slides and the closing notes here.*

</section>
