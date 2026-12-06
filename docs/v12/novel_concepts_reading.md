# A designer's reading of the concepts flagged as novel (5 Dec 2026)

This is a close reading of every concept that one of the round-3 pipelines called **feasible and novel**. It covers the 14 from the graph pipeline (G) and the 29 that both judges agreed on (J both), with 4 overlapping, so 39 in all. Each one is read against its requirement card, the way a design reviewer would read it.

**This is an opinion, not a measurement.** The reading was not blinded: I knew every concept had been flagged as novel. It also comes from the same rater as the E5 ratings, so it is not independent of them. The prior art named below is cited from memory and has not been checked in this pass. Do not quote these counts as results; they illustrate the measured numbers in `experiments.md` (E5, E5-R3, E5-P).

Columns:

- **Physics**: Linsey's 0–2 scale, applied to the concept as written.
  - 0 = physically wrong or far too weak.
  - 1 = works but hard, or only partly.
  - 2 = works with existing technology.
- **Brief**: whether it meets the hard constraints in the card's statement.
- **Like**: how much I like it as a design, from 1 to 5.
- **New?**: whether it uses a physical effect not already used for this job.

## Verdict

| | Count (of 39) |
|---|---|
| Physics wrong or far too weak (0) | 23 |
| Works but hard or partial (1) | 13 |
| Works with existing technology (2) | 3 |
| Physics works **and** meets the brief | 9 (2 more borderline) |
| Genuinely new effect for the job, as far as I know | **0** |

- **None of the 39 is a real innovation.** Of the 9 that work and meet the brief, every one has prior art I know of.
  - Some are the textbook answer, such as gecko microfibre pads.
  - The rest are an existing research line, such as ultrasonic droplet shedding and photonic-glass blue.
- **G's "new effect" picks are mostly unworkable.** 9 of its 14 have wrong physics, for example magnets on silicon or a density gradient that "reduces shear". Its strictness finds unusual effects, and unusual effects for a job are usually unusual because they don't work.
- **The judges are too lenient on physics.** Both judges called these 29 feasible, but I rate 16 of them physically wrong. That matches E5-P, where the judges passed concepts I had rated wrong.
- **The generator repeats itself.** Shape-memory-alloy pads appear 5 times for spacecraft gripping. None of them explains how changing shape makes a pad stick to a flat panel.

## The ones I like

1. **Ultrasonic droplet shedding for a radome** (`P-WET-02/ORG_KNOWN/1/3`, Like 4, Physics 2 for small radar covers).
   - This is the best of the set: no chemistry to wear off, and it suits small automotive or 5G covers.
   - It is not new: ultrasonic lens cleaning for camera covers already exists (Texas Instruments' ULC). For a large radome, power grows with area.
2. **Ultrasonic squeeze-film wafer gripper** (`P-ADH-02/NONE/0/4`, Like 4, Physics 2).
   - It fits a cleanroom with no vacuum and no residue well.
   - It is not new: ultrasonic non-contact grippers exist commercially and in research (Reinhart & Hoeppner 2000).
3. **Non-fading blue from correlated nanopores or gel** (`P-OPT-02/ORG_FAR/2/1`, `/2/4`, Like 3, Physics 1).
   - It is a real route to a non-iridescent blue that never fades.
   - As written it is weak: incoherent Rayleigh scattering gives only a pale blue, and a saturated blue needs short-range order (bird feathers; "photonic glass", Forster et al. 2010).
   - G called it novel only because no matching paper was indexed, so this is a gap in the paper index.
4. **Micro-patterned electroactive-polymer gecko pad for spacecraft** (`P-ADH-03/ORG_KNOWN/1/5`, Like 3, Physics 1).
   - It is a plausible way to make a dry pad conform at low preload.
   - Hybrid electrostatic/gecko pads already exist (Ruffatto, Parness & Spenko 2014).
5. **Gecko microfibre pads for a glass climber** (`P-ADH-01/NONE/1/0`, Like 3, Physics 2).
   - It is a correct design, but it is the known answer (Stickybot, Geckskin).
   - Judge J calling it novel is J's known-solution blind spot.

## All 39

| ID | Flag | Concept | Physics | Brief | Like | New? | Note |
|---|---|---|---|---|---|---|---|
| ADH-01/NATURE/1/2 | GJ | Capillary adhesion pads | 1 | no | 2 | no | The brief asks for dry pads; a liquid film leaves residue and runs out. Prior art: tree-frog pads, Vogel & Steen 2010. |
| ADH-01/NATURE/2/4 | G | Mussel-protein coating | 1 | no | 2 | no | Strong, but chemical bonds foul, so it is not reusable. Prior art: Lee et al. 2007. |
| ADH-01/NONE/1/0 | J | Gecko microfibre pads | 2 | yes | 3 | no | The textbook solution. |
| ADH-02/NATURE/0/3 | GJ | Magnetic-particle gripper | 0 | – | 1 | – | Silicon and glass are not magnetic. |
| ADH-02/NATURE/2/3 | G | MR-fluid gripper | 0 | – | 1 | – | A stiffening fluid gives no force on a flat, non-magnetic wafer; oily residue risk. |
| ADH-02/NONE/0/4 | J | Piezo vibration gripper | 2 | yes | 4 | no | Ultrasonic squeeze-film gripper; exists. |
| ADH-02/ORG_FAR/2/2 | G | MR fluid in a membrane | 0 | – | 1 | – | Same as above (a jamming gripper needs a shape to wrap). |
| ADH-02/ORG_KNOWN/2/2 | G | Ferrofluid "bond" | 0 | – | 1 | – | Ferrofluid is not attracted to glass; leaves residue. |
| ADH-02/PRINCIPLE_FAR/1/5 | G | EAP conformal gripper | 0 | – | 2 | – | Pressing on a flat face gives no holding force (electroadhesion, a different effect, would). |
| ADH-02/PRINCIPLE_FAR/2/1 | J | Magnetic shape-memory gripper | 0 | – | 1 | – | Changing shape is not adhesion. |
| ADH-03/NONE/1/0 | J | Microfibre interlocking pads | 1 | yes | 2 | no | 2 µm roughness gives little interlock. Prior art: JPL gecko gripper 2017. |
| ADH-03/NONE/1/4 | J | SMA gripping pads | 0 | – | 1 | – | A flat panel has nothing to grasp. |
| ADH-03/NONE/2/4 | J | SMA grips | 0 | – | 1 | – | Same. |
| ADH-03/ORG_KNOWN/1/5 | J | Micro-patterned EAP pads | 1 | yes | 3 | no | Hybrid electrostatic/gecko pads exist. |
| ADH-03/PRINCIPLE_FAR/0/4 | J | SMA adhesion pads | 0 | – | 1 | – | Same as the other SMA pads. |
| ADH-03/PRINCIPLE_FAR/1/2 | GJ | Capillary pads (non-volatile liquid) | 1 | no | 2 | no | An ionic liquid would survive vacuum, but the brief forbids residue on the target. |
| ADH-03/PRINCIPLE_FAR/1/4 | J | SMA wire grips | 0 | – | 1 | – | Same as the other SMA pads. |
| ADH-03/PRINCIPLE_FAR/2/4 | J | Heat-activated adhesive | 1 | borderline | 2 | no | Tack residue and a heater in vacuum; thermally switchable adhesives are an active field. |
| FLD-01/NATURE/0/5 | GJ | Gradient-density film | 0 | – | 1 | – | Density inside a solid film does not change the wall shear of the airflow. |
| FLD-01/ORG_FAR/1/4 | J | Active EAP texture film | 1 | no | 2 | no | The brief asks for a passive film; active riblets have been studied. |
| FLD-03/ORG_FAR/2/1 | J | Liquid-filled capillary channels | 0 | – | 1 | – | A liquid is about 50× more viscous than air and blows off the blade. |
| FLD-03/PRINCIPLE_FAR/1/2 | J | SMA surface actuators | 0 | – | 2 | – | SMA responds in seconds; turbulence control needs about kHz (wall oscillation is a real effect, wrong actuator). |
| MT-01/ORG_FAR/0/2 | J | Kingfisher wedge membrane | 0 | – | 1 | – | The beak shape eases impact pressure waves; it does nothing against static flooding pressure. |
| MT-03/ORG_FAR/0/4 | J | Thermoresponsive fog mesh | 1 | yes | 2 | no | Switchable-wettability fog harvesters exist; sensors add cost for a village. |
| OPT-01/ORG_FAR/2/1 | J | Liquid-crystal microchannel film | 1 | yes | 2 | no | Vague; a cholesteric pitch is what gives the green. LC security features are in use. |
| OPT-02/ORG_FAR/2/1 | G | Blue nanoporous film | 1 | yes | 3 | no | Needs correlated pores; photonic glass. |
| OPT-02/ORG_FAR/2/4 | G | Blue photonic gel | 1 | yes | 3 | no | Same. |
| OPT-03/ORG_FAR/1/5 | J | Hexagonal NIR grating | 0 | – | 2 | – | A grating reflects a narrow band and diffracts visible light, so the window looks hazy; 90% over 400 nm needs a multilayer. |
| STR-01/NONE/0/3 | G | Bladders inflate under load | 0 | – | 1 | – | Needs a pump and sensing on a drone; too weak (next row). |
| STR-01/NONE/1/4 | G | Pressurised panel | 0 | – | 1 | – | At 1 bar a 15 mm drop-stitch panel resists about 2 N·m of bending; the load needs about 30 N·m. |
| THM-05/NATURE/2/2 | J | Oscillating-flow heat exchanger | 1 | borderline | 2 | no | Pulsating-flow enhancement is known; actuator power and the 400 Pa limit are tight. |
| WET-01/NONE/2/3 | J | Capillary channels on PV glass | 1 | no | 2 | no | Wetting channels hold water and mud and scatter light; the brief asks for non-wetting. |
| WET-01/PRINCIPLE_FAR/1/2 | J | Vortex-induced slip | 0 | – | 1 | – | Impact vortices make no slip; slip comes from an air layer. |
| WET-02/NATURE/0/2 | J | Thermoresponsive coating | 0 | – | 2 | – | "Leidenfrost" needs about 200 °C; LCST polymers reach only about 90° contact angle, not 145°. |
| WET-02/NONE/2/2 | J | Heat-switched hydrophobic surface | 0 | – | 1 | – | Same. |
| WET-02/ORG_FAR/2/2 | J | Heated radome | 0 | – | 1 | – | Evaporating 10 mm/h of rain takes about 7 kW/m²; heated radomes are for ice. |
| WET-02/ORG_KNOWN/1/3 | J | Piezo droplet shedding | 2 | yes | 4 | no | Exists for camera covers; the best of the set. |
| WET-02/PRINCIPLE_FAR/0/2 | J | SMA texture-changing radome | 0 | – | 1 | – | A metal coating blocks the radio signal the radome must pass. |
| WET-02/PRINCIPLE_FAR/1/2 | G | Natural-convection radome | 0 | – | 1 | – | Buoyant air at about 0.1–0.5 m/s cannot move pinned millimetre drops. |

## What it means for the project

- It agrees with the E5 estimate: most likely no real innovation. The "fewer than 1%" figure given earlier was a judgement; the computed bound is 5.8% (0 of 50 random concepts, one-sided 95%).
- The best concepts are competent reuses of known solutions. The concepts that look new are new because their physics fails.
- The generator would gain most from a hard physics filter before novelty is judged. On this reading that would remove about 60% of the flagged set.
- E5-P showed the open-weight judges cannot yet be that filter reliably.

## Second reading: independent blinded reviewer (5 Dec 2026)

A separate reviewer agent read the same 39 concepts and rated them blind.

- **What it saw:** the concepts shuffled, with their requirement cards, from `results/n39/concepts.md`. The order key is in `results/n39/key.json`.
- **What it could not see:** pipeline flags, my verdicts or any repository file.
- **Rating method:** the same Linsey tree, and a web search for prior art before calling anything "not new". Its files are `results/n39/review.csv` and `review.md`. It checked its citations by web search; I have not re-checked them.

| | Me (unblinded, from memory) | Reviewer (blinded, web-checked) |
|---|---|---|
| Physics 0 / 1 / 2 | 23 / 13 / 3 | 17 / 14 / 8 |
| Mean like (1–5) | 1.72 | 1.59 |
| Novel (new effect for the job) | 0 | 0 (34 no with cited prior art, 5 unsure, all with physics 0) |

**Agreement on physics:**

- Exact score: 21 of 39 (κ 0.24 over three levels).
- Works or not: 27 of 39 (κ 0.40).
- This is lower than the agreement between the two blinded raters in E5-P (κ 0.76). One reason is that this set was picked to be unusual, which is exactly where physics calls are hardest.

**Where the reviewer's evidence corrects me** (I scored too low):

- **MR-fluid grippers (`ADH-02/NATURE/2/3`, `/ORG_FAR/2/2`):** field-controlled MR-fluid tack adhesion to glass has been demonstrated at about 7 kPa (Lanzetta & Iagnemma 2013). They still fail the no-residue brief.
- **Magnetic-particle elastomer (`ADH-02/NATURE/0/3`):** field-switched adhesion to non-magnetic objects is real (Testa et al. 2020), even though "magnetic attraction" is the wrong mechanism.
- **Heat-switched superhydrophobic coating (`WET-02/NONE/2/2`):** PNIPAAm on a rough substrate switches all the way to superhydrophobic (Sun et al. 2004). My claim of "only about 90°" was wrong.
- **Pressurised floor panels (`STR-01/...`):** about 30× short, which is inside the tree's 100× size rule. So they score 1, not 0.

**Where it is stricter than me:**

- **Ultrasonic wafer gripper (`ADH-02/NONE/0/4`):** squeeze films repel. The commercial grippers hold through Bernoulli or vacuum, which the brief rules out. I accept this; my 2 was too generous.
- **Liquid-crystal green film (`OPT-01/...`):** reflectance from path length in a single layer is a few percent, not 60%.
- **Piezo radome (`WET-02/ORG_KNOWN/1/3`, its 1 to my 2):** an electrode layer across the aperture would itself block the RF signal, so the piezo must be driven from the rim.

**Conclusion.** The two readings disagree on a third of the physics calls. They agree completely on the point the user asked about: **none of the 39 concepts flagged as novel uses a physical effect new to its job.**

- The reviewer found and cited prior art for 34 of them, including all 8 it rated as working with existing technology.
- The other 5 have broken physics, so whether they are new does not matter.
- Its top designs were gecko pads for glass climbing, a shape-memory-polymer dry adhesive for spacecraft, and microfibre pads for spacecraft. All three are known solutions.
- It found five possible gaps at the application level: a known effect on a product it may not have been published for. These are unverified, and none is a new effect. The radome piezo is the only one both readings liked.
