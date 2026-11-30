# Exploring the head direction circuit in *Danionella cerebrum*

---

## To walk home, an ant must track its heading

<img src="figures/seminar/ant.png" style="width:80%; height:auto; display:block; margin:30px auto;" />

Note:
- The ant leaves its nest (house) on a winding path (dashed), then walks straight back home
- At every step it adds up which way it faces (θ) and how far it walks: this is called path integration
- So it needs an internal compass: a signal in the brain that says which way it faces

---

## How does a brain keep an internal sense of direction, even in the dark?

Note:
- Ask aloud: how does a brain know which way it faces, even with no landmark in view?
- First part: what is known in rats, flies and zebrafish, then Manon's experiments in a new fish, *Danionella*

---

## Some cells code position, others heading

<div style="display:flex; justify-content:center; align-items:flex-start; gap:56px; margin-top:16px;">
  <figure style="margin:0; width:400px;">
    <img src="figures/intro/jeffery2015_fig1c.png" style="height:300px; width:auto; display:block; margin:0 auto;" />
    Paper: The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat | O'Keefe & Dostrovsky, *Brain Research*, 1971
  </figure>
  <figure style="margin:0; width:400px;">
    <img src="figures/intro/taube1990_fig3c.png" style="height:300px; width:auto; display:block; margin:0 auto;" />
    Paper: Head-direction cells recorded from the postsubiculum in freely moving rats. | Taube, Muller & Ranck, *J. Neurosci.*, 1990
  </figure>
</div>

Note:
- Recordings of single neurons in rats moving freely
- Left: black line = the rat's path in a square box; red dots = where one hippocampus neuron fired. It fires in one place only: a place cell
- Right: firing rate of one neuron against head direction. It fires (~100 spikes/s) only near 270°: a head direction cell
- It fires for that direction anywhere in the box, and still in the dark: the brain keeps the heading itself

---

## Sorted by preferred direction, they form a ring

<div class="r-stack" style="width:92%; margin:0 auto;">
  <img src="figures/seminar/ring_1.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/ring_2.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/ring_3.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/ring_4.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/ring_5.png" style="width:100%; height:auto;" />
</div>

<div style="display:flex; justify-content:center; gap:40px;">
  Paper: A model of the neural basis of the rat's sense of direction | Skaggs, Knierim, Kudrimoti & McNaughton, *NeurIPS*, 1995
  Paper: Representation of spatial orientation by the intrinsic dynamics of the head-direction cell ensemble: a theory | Zhang, *J. Neurosci.*, 1996
</div>

Note:
- Click through 5 steps. Each cell fires most at one heading, its **preferred direction**; in the brain, cells with close preferred directions are not neighbours
- Placed on a circle by preferred direction, only cells near the current heading fire: a bump of activity that moves round as the animal turns
- Model: each cell excites its ring neighbours and inhibits all the others, which keeps one single bump. This is a ring attractor
- No input: the bump stays put, so heading is remembered. Head-turn signals push it round, so turns are added up

---

## In flies, one activity bump turns with the animal

<video data-autoplay loop muted data-src="figures/intro/seelig2015_video6.mp4" style="max-height:440px; width:auto; display:block; margin:10px auto;"></video>

Paper: Neural dynamics for landmark orientation and angular path integration | Seelig & Jayaraman, *Nature*, 2015

Note:
- A fly is held in place and walks on a floating ball, in the dark; a microscope films neurons that light up when active (calcium imaging)
- Top: compass neurons (E-PG) in a ring-shaped brain region, the ellipsoid body. Point at the single bright spot going round
- Graph: bump position (red) follows how much the fly turned on the ball (blue). No visual cue; movie at 2× speed, PVA = population vector average

---

## Zebrafish larvae have a heading ring too

<div style="display:flex; align-items:center; justify-content:center; gap:40px; margin-top:16px;">
  <img src="figures/zebrafish/petrucco2023_fig1gh.png" style="width:48%; height:auto;" />
  <div style="width:44%;">

- Map of heading across both sides of the anterior hindbrain
- The bump turns with directional swims
- Mutual inhibition holds the ring

Paper: Neural dynamics and architecture of the heading direction circuit in zebrafish | Petrucco et al., *Nature Neuroscience*, 2023

  </div>
</div>

Note:
- Same kind of ring in zebrafish larvae, about one week old
- Top left: each dot is one neuron, placed by its weights on the two main activity patterns (principal components). The neurons form a ring; colour = angle on the ring
- Top right: same colours on the brain: the angle is laid out in space across both sides of the hindbrain. These neurons (r1π) are inhibitory
- Bottom: ~100 neurons sorted by ring angle over 1000 s; the bright band (the bump) moves when the fish swims left or right

---

## Turns move the bump, landmarks anchor it

<div style="display:flex; align-items:center; justify-content:center; gap:48px; margin-top:16px;">
  <img src="figures/seminar/skaggs_inputs.png" style="height:450px; width:auto;" />
  <div style="width:44%;">

- Also auditory, olfactory and proprioceptive inputs

<ul class="fragment" style="margin-top:24px;">
  <li>How are these cues combined?</li>
  <li>How does the circuit mature?</li>
</ul>

  </div>
</div>

Footnote: Schematic after Skaggs et al. (1995)

Note:
- Model schematic. Outer grey ring: head direction cells. Inner white rings: rotation cells, one ring for each turning direction
- Vestibular cells (inner ear, sense head turns) drive the rotation cells, which push the bump left or right
- Visual cells fire when a landmark is at a given angle and excite the head direction cells for that heading, pulling back a bump that drifted
- Click: open questions. The zebrafish ring was found at 7–9 days; after ~2 weeks zebrafish are too opaque and big to image, so another fish is needed

---

## Adult *Danionella* stay small and transparent

<div style="display:flex; align-items:flex-start; justify-content:center; gap:40px; margin-top:24px;">
  <img src="figures/seminar/adult_danionella.jpg" style="width:42%; height:auto;" />
  <img src="figures/seminar/irrawaddy.jpg" style="width:46%; height:auto;" />
</div>

Note:
- *Danionella cerebrum*: a fish about 1 cm long as an adult, from rivers in Myanmar (Irrawaddy basin, right)
- It stays small and almost transparent all its life, so its brain can be imaged through the skin, even in adults

---

## It has the smallest known vertebrate brain

<div style="display:flex; align-items:center; justify-content:center; gap:32px; margin-top:12px;">
  <img src="figures/seminar/dt_zf.png" style="height:280px; width:auto;" />
  <img src="figures/seminar/dt_brain.jpg" style="height:280px; width:auto;" />
  <img src="figures/seminar/zebrafish_adult.jpg" style="height:180px; width:auto;" />
</div>

<div style="display:flex; justify-content:center; gap:40px; margin-top:12px;">
<div style="width:46%;">

- Larva stays clear; zebrafish is already pigmented
- Calcium indicator GCaMP6s in all neurons

</div>

Paper: Transparent *Danionella translucida* as a genetically tractable vertebrate brain model | Schulze et al., *Nature Methods*, 2018

</div>

Note:
- Left: larvae of *Danionella* (DT) and zebrafish (ZF), from above and from the side: zebrafish already has dark pigment, *Danionella* is clear
- Middle: a *Danionella* line where every neuron makes GCaMP, a protein that glows green when the neuron is active
- Right: adult zebrafish, for comparison. DT: the lab strain used to be called *D. translucida*

---

## We image the whole brain twice per second

<img src="figures/seminar/setup.png" style="width:88%; height:auto; display:block; margin:20px auto;" />

Footnote: Setup from Leonardo Demarchi's PhD: *Visuomotor control in Danionella cerebrum*

Note:
- Light-sheet microscope: a thin sheet of laser light lights one brain slice at a time, filmed by a camera. Moving the sheet: whole brain twice per second
- The head is held in gel (agarose) in a glass tube; the tail is free and filmed, to see when the fish swims
- A projector shows a pattern under the fish: its virtual world. Right: one raw brain slice, seen from above

---

## We extract the activity of every neuron

<img src="figures/seminar/preprocessing.png" style="width:94%; height:auto; display:block; margin:20px auto;" />

Note:
- Left: one raw slice of the brain at one moment
- Middle: an algorithm finds each neuron as a bright blob and keeps its position (~10⁴ neurons per fish)
- Right: brightness of one neuron over time, as ΔF/F: the change in fluorescence divided by its baseline. Peaks = moments the neuron was active

---

## Turning the scene mimics a turn of the head

<img src="figures/seminar/divers.jpg" style="width:84%; height:auto; display:block; margin:16px auto;" />

**Fictive heading**: the angle of the projected scene

Note:
- A diver finds the way by watching landmarks: when the diver turns, the scene shifts
- The head direction system does the same in a new place: it locks onto what it sees
- The fish cannot turn, so we turn the world instead: a projected pattern with landmarks. Its angle is the fictive heading

---

## The scene turns by ±90° and pauses for 10 s

<div class="r-stack" style="width:76%; margin:10px auto;">
  <img src="figures/seminar/protocol_1.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/protocol_2.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/protocol_3.png" style="width:100%; height:auto;" />
</div>

**Open loop**: the fish's swims do not move the scene

Note:
- Click through. The pattern rotates by 90° left or right, then stays still for 10 s, again and again
- Open loop: the fish's swims have no effect on the pattern. In closed loop (later), its swims turn the pattern, like a video game
- Grey: fictive heading over time. For each angle, a signal is 1 when the scene is at that angle (black, here 90°), 0 otherwise; every neuron is correlated with it

---

## Single neurons fire most at one fictive heading

<img src="figures/seminar/traces_polar.png" style="width:92%; height:auto; display:block; margin:20px auto;" />

Note:
- Left: for 0°, 90°, 180° and 270°, the neuron that best matches that angle's on/off signal (black). Its activity rises each time the scene sits at that angle
- Right: same neurons as polar plots (distance from centre = activity, angle = heading). Each points one way, like a rat head direction cell
- Caveat: at a given angle the eyes see the same image, so a purely visual neuron would also do this

---

## A neuron's preferred direction is a mean heading

<div style="display:flex; align-items:center; justify-content:center; gap:40px; margin-top:16px;">
  <img src="figures/seminar/tuning.png" style="width:44%; height:auto;" />
  <div style="width:50%; text-align:left;">

$$\varphi_n = \arg \sum_t r_n(t)\ e^{i\theta(t)}$$

- $\varphi_n$: preferred direction of neuron $n$
- $r_n(t)$: its activity at time $t$
- $\theta(t)$: fictive heading

  </div>
</div>

Note:
- Left: a tuning curve, the neuron's average activity at each heading; it peaks at one angle
- Formula: write each heading as an arrow ($e^{i\theta}$), add the arrows over time weighted by the neuron's activity; the direction of the sum is the preferred direction
- In words: the average heading while the neuron is active
- Open point: headings shown longer count more; averaging the tuning curve, $\arg \sum_\theta \bar r_n(\theta) e^{i\theta}$, would count every angle once

---

## The population vector recovers the heading

$$\vec v(t) = \sum_n r_n(t)\ e^{i\varphi_n}$$

<img src="figures/seminar/decoding.png" style="width:80%; height:auto; display:block; margin:10px auto;" />

Note:
- Now the reverse: read the heading from all neurons at once (decoding). Each neuron is an arrow toward its preferred direction, as long as its current activity
- Left: these arrows at one moment (blue); their sum (red) is the **population vector**. Its direction is the decoded heading
- Right: decoded heading (red) and real scene angle (grey) over time: they match

---

## The decoder predicts heading on held-out data

<img src="figures/seminar/dark_protocol.png" style="width:80%; height:auto; display:block; margin:6px auto;" />

<div class="r-stack" style="width:66%; margin:0 auto;">
  <img src="figures/seminar/dark_dec_1.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/dark_dec_2.png" style="width:100%; height:auto;" />
</div>

Note:
- Top: new protocol. Black and white flashes, then 45° rotations with 20 s pauses, then darkness (no pattern)
- The flashes find neurons that only respond to light level; these are removed
- Bottom (click): preferred directions computed on the first part (purple, training), then used to decode the next part (blue, test) from the green line
- Keep the dark part (grey) for later

---

## In all six fish, the error is far below chance

<img src="figures/seminar/dark_error.png" style="width:52%; height:auto; display:block; margin:20px auto;" />

Note:
- One column per fish. Y axis: average error between decoded and real angle on the test part, in degrees
- Blue: real data, 20–40°. Orange: a control where the link between activity and heading is broken (shuffle), about 90°, a random guess
- So heading is decoded in every fish. Also found with simpler protocols in 15 fish

--

## Under continuous rotation, activity traces a ring

<div style="display:flex; align-items:center; justify-content:center; gap:30px; margin-top:16px;">
  <img src="figures/manon/continuous_pca.png" style="width:46%; height:auto;" />
  <div style="width:48%;">
    <img src="figures/manon/continuous_decoding.png" style="width:100%; height:auto; display:block;" />

- Continuous rotation, open loop (N = 2)

  </div>
</div>

Note:
- Only if asked. From Manon's thesis committee (TAC) report
- Here the scene turns continuously. Left: activity summarised in two numbers (principal components); points coloured by scene angle form a ring
- Same signature as the zebrafish ring (Petrucco 2023). Right: decoded angle follows the rotation

---

## In the dark, the heading holds or jumps by 180°

<div style="display:flex; align-items:center; justify-content:center; gap:40px; margin-top:12px;">
  <img src="figures/seminar/dark_drift90.png" style="height:420px; width:auto;" />
  <div style="width:42%;">

- Expected: slow drift from the last heading

<ul class="fragment">
  <li>Jumps follow the last rotation (<span style="color:#c0392b;">+90°</span>, <span style="color:#2e6da4;">−90°</span>)</li>
</ul>

  </div>
</div>

Note:
- One line per fish (7 fish). Y: decoded heading after the light goes off, minus the last heading seen; 0 = heading held
- Expected for a heading memory: stay near 0 and drift slowly, as rat head direction cells do in the dark
- Seen: some fish stay near 0, others jump by 180–200°. Click: the jump follows the last rotation before dark (red +90°, blue −90°)
- A purely visual neuron would give a random angle in the dark. Back to this in the second part

---

## Over 250 s, plateaus alternate with sudden steps

<img src="figures/seminar/dark_drift250.png" style="width:80%; height:auto; display:block; margin:16px auto;" />

Note:
- Same fish, now over 250 s of darkness
- Long flat stretches (heading held), broken by sudden steps
- Hypothesis: the fish's own swims turn the bump, as in path integration. Next slide

---

## Some steps coincide with tail bouts

<img src="figures/seminar/dark_tail.png" style="height:480px; width:auto; display:block; margin:12px auto;" />

Note:
- Three fish after the light goes off. Grey: tail movements (how strongly the fish turns); colour: decoded heading
- Several steps in the heading happen together with tail movements: a hint that turns move the bump
- Not measured yet: by eye only

---

## A new scene should shift all preferred directions

<div style="display:flex; align-items:center; justify-content:center; gap:48px; margin-top:16px;">
  <img src="figures/seminar/remap_ring.png" style="height:400px; width:auto;" />
  <div style="width:44%;">

- Visual neurons have no reason to shift together

  </div>
</div>

Note:
- The ring of head direction cells: in a new environment the whole ring turns as one, so every preferred direction shifts by the same angle
- The angle itself does not matter (a new pattern has no true north); what matters is that the neurons keep their order
- Visual neurons respond to features of their own image, so they have no reason to shift together: this test separates the two

---

## One −78° shift realigns the decoder

<img src="figures/seminar/remap_protocol.png" style="width:52%; height:auto; display:block; margin:4px auto;" />

<div class="r-stack" style="width:70%; margin:0 auto;">
  <img src="figures/seminar/remap_dec_1.png" style="width:100%; height:auto;" />
  <img class="fragment" src="figures/seminar/remap_dec_2.png" style="width:100%; height:auto;" />
</div>

Note:
- Protocol (top): flashes, rotations with pattern 1, black screen, rotations with a different pattern 2
- Decoder trained on pattern 2 (right, purple). Used on pattern 1 (left, blue) it fails: the angles do not match
- Click: adding the same −78° to every decoded angle realigns it (green). One shift for the whole population, as a ring predicts

---

## Single neurons shift by about the decoder's angle

<div style="display:flex; align-items:center; justify-content:center; gap:40px; margin-top:16px;">
  <img src="figures/seminar/remap_hist2.png" style="width:58%; height:auto;" />
  <div style="width:36%;">

- Fish 1: mean shift −70°, close to the −78° that realigns the decoder
- Seen in 2 of 3 fish, ~50 cells each

  </div>
</div>

Note:
- Each neuron tuned in both scenes: preferred direction with pattern 2 minus with pattern 1. One histogram colour per fish
- Fish 1 (blue): neurons cluster near −70°, close to the decoder's −78°. Two numbers: average of single neurons vs one shift for the whole decoder
- Fish 2: peak at ±180° (both ends of the axis are the same angle). Spread is large (R = 0.44; 1 = all identical, 0 = random): outliers may lie outside the circuit

---

## Tuned neurons cluster in the cerebellum

<div style="display:flex; align-items:center; justify-content:center; gap:48px; margin-top:16px;">
  <img src="figures/seminar/localisation.png" style="height:440px; width:auto;" />
  <div style="width:42%;">

- ~50 per fish (N ≈ 21)
- More dorsal than in zebrafish

<ul class="fragment">
  <li>Inhibitory or excitatory?</li>
</ul>

  </div>
</div>

Note:
- Where angle-tuned neurons are, pooled over ~21 fish after aligning all brains to a common one; warm colours = many neurons
- About 50 per fish, in the cerebellum, more to the top (dorsal) than the zebrafish ring
- Click: zebrafish ring neurons are inhibitory (they release GABA). Are ours?

---

## A gad1b line will show if they are inhibitory

<img src="figures/seminar/huc_gad1b.jpg" style="width:80%; height:auto; display:block; margin:16px auto;" />

Note:
- Genetic lines: HuC labels all neurons; gad1b labels only inhibitory (GABA-releasing) neurons, as in the zebrafish study
- Next: image the gad1b line with the same protocol, to see whether the tuned neurons are inhibitory

--

## gad1b recordings show no angle neurons yet

<div style="display:flex; align-items:center; justify-content:center; gap:30px; margin-top:16px;">
  <img src="figures/manon/gad1b.png" style="height:330px; width:auto;" />
  <img src="figures/manon/gad1b_map.png" style="height:330px; width:auto;" />
</div>

- Strong ventral activity; left and right rotation neurons found (N = 2)

Note:
- Only if asked. From Manon's thesis committee report; two fish of the gad1b line
- Right: neurons correlated with leftward (red) and rightward (green) rotations of the pattern. No angle-tuned neurons so far

---

## Results summary

1. Single neurons fire most at one fictive heading
2. In the dark, the decoded heading holds for minutes
3. In a new scene, preferred directions shift together

Note:
- Results 1 and 2 so far; remapping (3) not yet
- From her notebooks, then step by step from the raw activity. Four recordings: three from the first part, plus her newest, designed for darkness

--

## The analyses use four recordings

| Recording | Neurons | What the fish saw |
|---|---|---|
| 2024-06-13 run_23 | 33,716 | closed loop, no landmark |
| 2024-06-13 run_24 | 33,529 | closed loop, landmarks |
| 2025-05-28 run_03 | 55,760 | open loop, dark |
| 2026-10-09 run_04 | 42,781 | open loop, 2 dark blocks |

Note:
- Only if asked. Run names = recording date and run number. Closed loop: the fish's swims turn the scene; open loop: the program turns it
- All four show a moving pattern; run_03 and run_04 start with flashes. In run_04's dark blocks, the hidden scene keeps turning
- ΔF/F from Leonardo's pipeline; spikes estimated with blind sparse deconvolution

---

<video data-autoplay loop muted data-src="figures/reanalysis/movie_run_03.mp4" style="max-height:620px; width:auto; display:block; margin:6px auto;"></video>

Note:
- Open-loop recording from the first part, played about 5× faster. Top left: the brain from above and from the side; red dots = neurons firing now
- Middle: the scene under the fish, redrawn from the projector log. Right: scene angle (black) and angle decoded from the brain (orange)
- Bottom, from top: scene angle vs decoded angle, tail movements, fraction of neurons active. Yellow = flashes, grey = dark
- Point at the bottom trace: it jumps every time the tail moves. This swim activity is removed before decoding (backup if asked)

---

## A Bayesian decoder reaches 8° in open loop

<div style="display:flex; align-items:center; justify-content:center; gap:24px; margin-top:10px;">
  <img src="figures/reanalysis/pv_vs_bayes.svg" style="width:54%; height:auto;" />
  <div style="width:43%; text-align:left;">

**Bayesian decoder**: the heading that best explains the activity

$$\begin{aligned} \mathbf r(t) &= \mathbf f(\theta) + \boldsymbol\varepsilon, \quad \boldsymbol\varepsilon \sim \mathcal N(0, \Sigma) \\\\ \hat\theta(t) &= \arg\max_\theta P\big(\mathbf r(t) \mid \theta\big) \end{aligned}$$

- $\mathbf r(t)$: activity of the 300 most tuned neurons
- $\mathbf f(\theta)$: their tuning curves at heading $\theta$
- $\Sigma$: how they fluctuate together

  </div>
</div>

Note:
- Say first: both decoders are trained on one part of the recording and tested on the rest. Picking neurons on the tested part makes errors look smaller
- Model: activity = tuning curves + Gaussian noise; Σ says which neurons fluctuate together, so a shared rise (a swim) counts once
- Inference: try all 72 headings in 5° steps, keep the one under which the activity is most likely
- Open loop: population vector 51°, Bayesian 8°. Closed loop stays at 60–80°: the fish holds a few headings for minutes. From here on, the open-loop fish

--

## Decoding errors rise to 50–80° on held-out data

<img src="figures/reanalysis/pv_errors.svg" style="width:80%; height:auto; display:block; margin:10px auto;" />

Note:
- Only if asked. Population vector of the first part, on the 500 neurons that follow heading best. Y: median error between decoded and real angle; dashed line: chance (90°, a random guess)
- Grey: neurons picked on all the data, including the part decoded. Neurons that follow heading there by chance get picked, so the error looks small
- Blue: neurons and preferred directions fitted on training data only (5 parts, each decoded from the other 4: cross-validation). Error rises 2–3×; open loop 18° to 51°
- Say aloud: Manon's current notebook picks neurons on all the data; her earlier prediction notebook held out the test part

--

## Decoder errors in the three lit recordings

| Median error | No landmark | Landmarks | Open loop |
|---|---|---|---|
| Population vector, picked on all data | 25° | 41° | 18° |
| Population vector, cross-validated | 62° | 83° | 51° |
| Balanced population vector | 75° | 60° | 28° |
| Bayesian, noise covariance | 84° | 74° | 8° |

Note:
- Only if asked. All cross-validated except the first row. Chance ~90° everywhere
- Balanced population vector (Manon's choice of neurons): same number of neurons in each 45° sector, so no direction dominates; it does best in run_24 (60°, p = 0.005)
- To discuss with Manon: in the notebook's shuffle test, tuning is averaged with the unshifted heading, so every shuffle comes out the same

--

## A swim bout activates up to a third of neurons

<img src="figures/reanalysis/swim_run_23.svg" style="width:86%; height:auto; display:block; margin:10px auto;" />

Removed before any heading analysis: activity explained by the tail and by the whole brain

Note:
- Only if asked. Closed loop, no landmark. Top: % of all neurons active at each moment (~5% at rest). Bottom: tail movement. Every swim bout lights up 15–30% of the brain
- Tail movement correlates with 42–63% of neurons, depending on the recording
- Problem: in closed loop heading changes only when the fish swims, so any neuron that fires during swims looks tuned to heading
- Fix: for each neuron, the part explained by tail, turning and whole-brain activity is subtracted; what remains is used from here on

---

## Heading is read only while the scene is visible

<img src="figures/reanalysis/run03_timeline.svg" style="width:96%; height:auto; display:block; margin:16px auto;" />

Note:
- Open-loop fish, Bayesian decoder. Black: scene angle; red: decoded angle. Yellow: plain white or black flashes; grey: dark
- Scene on: red sits on black (error 4° when still, 10° while turning). Flashes and dark: red is scattered (84°, 99°: chance)
- Between rotations the scene sits at one of four angles: four images, easy to tell apart for purely visual neurons
- So while the scene is on, heading and image cannot be told apart; only flashes and darkness can

--

## The decoder's neurons lie in the rostral half

<img src="figures/reanalysis/bayes_neurons_run_03.png" style="height:470px; width:auto; display:block; margin:6px auto;" />

Note:
- Only if asked. The 300 neurons used by the Bayesian decoder, from above (left) and from the side (right); colour = preferred heading
- A tight cluster at the edge of the brain (x ≈ 440, y ≈ 350 µm) all prefer ~120°
- Real visual neurons, or projector light leaking at the tissue edge? To check on the raw images

---

## Tuned neurons peak three times per turn

<img src="figures/reanalysis/mi_run_24_neurons.png" style="width:96%; height:auto; display:block; margin:30px auto;" />

The landmark image has three openings, 120° apart

Note:
- Closed loop with landmarks. Each panel: one of the 6 neurons that tell most about heading; their activity (y) against heading, 0–360° (x)
- A head direction cell has one peak. These have three, one per opening of the image: 72% of informative neurons
- Open loop, image with two opposite sectors: two peaks (55%). So the tuned neurons behave like visual neurons
- Next: darkness, where vision is gone

--

## Informative neurons were picked by mutual information

- Mutual information between activity and heading
- Bias corrected with 200 time-shifted headings
- False discovery rate 5%

Note:
- Only if asked. Mutual information: how much knowing the heading tells about a neuron's activity, in bits (0 = nothing)
- Activity in 4 levels, heading in 12 bins. Small samples inflate it, so the value for time-shifted headings is subtracted; false discoveries kept under 5%
- Informative: 0.4–2% of neurons, 14% in the newest recording; best 0.2–0.6 bits. Newest recording (larger image): one peak dominates (48%)

--

## Principal components show no ring

<div style="display:flex; align-items:center; justify-content:center; gap:30px; margin-top:16px;">
  <img src="figures/reanalysis/ring_run_23.png" style="width:62%; height:auto;" />
  <div style="width:32%;">

- A heading network makes two principal components trace a circle
- One recording passes, with a blob

  </div>
</div>

Note:
- Only if asked. Test from Petrucco 2023: principal components are the main patterns of joint activity; in a heading network two of them trace a circle
- It does not use heading to pick neurons, so the choice of neurons cannot bias it. Run on the whole brain and on 41–48 regions, every pair of the first 6 components
- Only run_23 passes (p = 0.005), and it shows a blob, not a ring; run_24 p = 0.85, run_03 p = 0.80

---

## In the dark, the decoded angle stays near 0°

<img src="figures/reanalysis/run04_dark.svg" style="width:96%; height:auto; display:block; margin:16px auto;" />

Note:
- Manon's newest recording, its two dark blocks. Black: scene angle; it keeps turning in steps while hidden (grey, 80 s). Red: Bayesian decoder trained in the light only
- Ask aloud: a heading memory would hold the last angle, or follow the hidden turns. Instead red sits near 0° in both blocks
- Not related to the fish's own turns either (r = −0.22, p = 0.27). The balanced population vector does the same
- After the light returns, 20–60 s before red follows black again

---

## The whole brain changes state in the dark

<img src="figures/reanalysis/rbm_dark_run_04.svg" style="width:92%; height:auto; display:block; margin:4px auto;" />

RBM: 100 groups of neurons that fire together; 45 change in the dark

Note:
- An RBM learns groups of neurons that tend to fire together, without being told the heading. Here 100 groups for 42,781 neurons
- Top: the 45 groups that change in the dark, alike in both blocks: 19 more active, 26 less (red above average, blue below). 21 also follow the scene angle
- Middle: angle read from the 43 angle-tuned groups. Bottom: how much their pattern looks like any of 12 lit patterns (one per 30°): high in light, low in dark
- So in the dark the brain is in a state unlike any lit heading; recovery takes 20–60 s. Next: what this shared change does to a population vector

--

## Light-off neurons lie near the tuned neurons

<img src="figures/reanalysis/unit_maps_run_04.png" style="height:470px; width:auto; display:block; margin:6px auto;" />

Note:
- Only if asked. Columns: three groups that change in the dark, one angle-tuned group (right). Rows: each group's 500 main neurons from above, from the side, then its activity (grey = dark)
- Left group: burst when the light goes off, then stays high. Next two: burst only, back to normal in 10–40 s
- All in the same front (rostral) region as the tuned neurons. Atlas work started: it may be the optic tectum, a visual area; to confirm

---

## Quieter neurons flip the vector to one side

<img src="figures/reanalysis/pv_artifact.svg" style="width:80%; height:auto; display:block; margin:10px auto;" />

Note:
- Schematic with made-up arrows; 36° is the real value in the open-loop fish
- Activity is measured relative to each neuron's average, so firing less than usual counts as a vote for the opposite side
- In the dark every selected neuron fires a bit less, so the vector swings away from the crowded side: a fixed angle, whatever the last heading
- Question for Manon: could the plateaus in the dark (first part) come from this? Her own notebook shows her neurons dropping in the dark

--

## This predicts −144°; the decoders give −133°

$$\vec v(t) = \sum_n r_n(t)\ e^{i\varphi_n}$$

- $\vec v(t)$: population vector at time $t$
- $r_n(t)$: activity of neuron $n$, relative to its average
- $\varphi_n$: preferred direction of neuron $n$

If every $r_n$ drops by the same amount, $\vec v$ moves along $-\sum_n e^{i\varphi_n}$, here −144°.

Note:
- Only if asked. Same formula as in the first part. If all activities drop by the same amount, the vector moves by minus the sum of unit arrows: opposite to 36°, so −144°
- Open-loop fish: last heading in the light 90°, then dark. The population vector reads −133°; every decoder lands between −108° and −150°
- Manon's selected neurons also drop in the dark, so this may explain the plateaus of the first part; to look at together

--

## The Bayesian decoder lands there too

- Picked neurons drop in the dark: z from +0.06 to −0.18
- The shared drop is 1.5× larger than everything else
- Bayesian decoder: −130 to −150°

Note:
- Only if asked. Open-loop recording (run_03), dark period 772–1032 s
- z-score = activity in standard deviations from its mean. This shared drop is 1.5× larger than all other changes
- The Bayesian decoder models shared fluctuations, but its tuning curves are image responses; read in neurons without input, it lands at −130 to −150°

---

## Darkness during closed loop?

- Closed loop, then dark: does the bump follow the fish's turns?
- Rotate the landmark against the background texture

Note:
- In the dark the fish sees nothing either way; closed loop first teaches it that its turns move the scene, so a heading network should keep adding them up
- The turn test was already done on open-loop dark blocks (run_04: no relation, r = −0.22); closed loop first is what's new
- Rotating the landmark against the background tells whether neurons follow the landmark or the rest of the scene
- Ask Manon whether any of her six other dark recordings were in closed loop (2025-03-19, 2025-04-08, 2025-04-15, 2025-04-17, 2024-11-21, 2026-04-16)

--

## Only 3 of 39 larvae steer in closed loop

<div style="display:flex; align-items:flex-start; justify-content:center; gap:30px; margin-top:16px;">
  <img src="figures/manon/behaviour_good.png" style="height:300px; width:auto;" />
  <img src="figures/manon/behaviour_bursty.png" style="height:300px; width:auto;" />
</div>

- Suspect: lateral infrared light. Next: behaviour-only rig

Note:
- Only if asked. From Manon's thesis committee report. Closed loop needs fish that steer the scene
- Blue: fish orientation in the virtual world; orange: target direction set by the moving pattern. Left: follows the target; right: short bursts only
- About half the larvae swim continuously, but only 3 of 39 follow the pattern. Suspected cause: infrared light from the side

---

## Conclusions

<div style="width:72%; margin:0 auto; text-align:left;">

<!-- *Manon's project* -->

- Cerebellar neurons follow the scene's angle
- Decoded heading holds in the dark
- New scene: neurons shift together

*First look*

- Signal only with the scene visible
- Dark plateaus may come from the decoder
<!-- - Next: closed loop, then dark -->

</div>

Note:
- Back to the question: how does a brain keep a sense of direction in the dark? Manon looks for a heading circuit in *Danionella*, imaging its whole brain
- Manon's results: ~50 neurons per fish tuned to the scene's angle, a decoded heading that holds in the dark, a common shift in a new scene
- First look at the data: the signal follows what the fish sees, and the dark plateaus may come from the decoder. To discuss together
- Next: closed loop, then dark; the gad1b line will tell whether the neurons are inhibitory
