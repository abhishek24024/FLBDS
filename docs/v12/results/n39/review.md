# Independent concept review: 39 machine-generated concepts

Reviewer stance: senior design reviewer (physics, materials, mechanical). I read only concepts.md and web sources. Physics scores use Linsey's feasibility tree on each concept as written: 0 = a tree question fails, 1 = possible but needs a major development, 2 = existing technology suffices.

## Overall verdict

**None of the 39 is novel.** Every concept that survives the physics check uses an effect that is already published, patented or sold for this same function. Five are marked "unsure" on novelty, but only because the effect they name is not a real lever (5, 13, 23, 31, 38), so novelty does not matter for them.

| Measure | Counts |
|---|---|
| Physics | 0: **17**, 1: **14**, 2: **8** (3, 15, 20, 21, 24, 25, 32, 34) |
| Brief (hard constraints) | yes: 8, borderline: 23, no: 8 |
| Novel | yes: **0**, no: 34, unsure: 5 (all have physics 0) |
| Like (1-5) | 1: 23, 2: 11, 3: 3, 4: 2 |
| Physics 2 and brief "yes" | 15, 25, 32 |

Patterns:
- **The generator recombines a short list of buzz-effects.** These are SMA, EAP, MR fluid, piezo, thermoresponsive and capillary. It drops them onto the brief without asking whether the effect produces the needed force.
- **Seven SMA "adhesion/grip" concepts.** Six of them (11, 26, 30, 39 for spacecraft; 9, 13 elsewhere) fail the physics outright. On a featureless panel, shape recovery creates no normal attachment.
- **Named mechanisms are often wrong even when the hardware would work.** Examples: Leidenfrost in 7 and 37, Rayleigh/Mie in 16 and 22, friction/interlocking in 32, "magnetic attraction" in 33, "reversing the field" for electrostriction in 19.
- **Several concepts break an explicit constraint.** Examples: active EAP for a "passive" film (4), liquid pads where "dry pads" are required (21), liquid on wafers or client spacecraft where "no residue" is required (3, 27, 34), a metal SMA coating on an RF radome (13).

**Possible application-level gaps.** These are known effects that may not yet be published for this exact product. I did not search exhaustively, so all are unverified:
- 29: piezo drop-shedding on a radar/5G radome. It is known for camera covers.
- 28: a dielectric high-contrast grating as a solar-control window film.
- 25: a shape-memory-polymer dry adhesive for spacecraft-servicing pads.
- 34: ionic-liquid capillary pads in vacuum (but these fail the brief).
- 7: a thermally switched superhydrophobic radome.

None of these is a new physical effect.

**My top 3 as a designer:**
1. **#15, gecko-type microfiber pads for glass-climbing robots** (physics 2, brief yes, like 4). It meets every constraint: dry, unpowered, reusable, low preload. The adhesion margin is demonstrated (Waalbot). It is textbook prior art, though.
2. **#25, thermally switched adhesive pads for spacecraft servicing** (physics 2, brief yes, like 4). Read as a shape-memory-polymer dry adhesive, it conforms soft at low preload, locks on cooling and releases on reheating. It leaves no residue and works in vacuum. This is the best fit to the hardest brief in the set (Eisenhaure & Kim, Illinois).
3. **#32, microfiber gripping pads for spacecraft** (physics 2, brief yes, like 3). This is flight-relevant prior art (Jiang et al. 2017). It only works by van der Waals contact under shear loading, not by the friction/interlocking the concept names.

Runner-up: #29, piezo drop-shedding on a radome. It is a sensible transfer from automotive camera covers, if driven from the rim rather than as an electroded layer across the RF aperture.

---

## Per-concept notes

**1. Thermally-responsive fog harvester.** Physics 1, brief yes, like 2, novel no.
- The 100 m² mesh alone yields enough water: 3e-4 kg/m³ × 5 m/s × 28,800 s ≈ 43 kg/m²/day of incoming fog. At ~20% capture and 0.7 drainage that is ~6 L/m²/day, ≈600 L/day against the 350 L/day target.
- The PNIPAAm switch adds nothing to an impact-limited mesh and brings outdoor-durability risk.
- Prior art: Yang et al., "Temperature-triggered collection and release of water from fogs by a sponge-like cotton fabric," Adv. Mater. 2013 (PolyU/TU Eindhoven), https://www.polyu.edu.hk/archive/media-releases/en/index_id_2447.html

**2. Microchannel LC film (green security).** Physics 0, brief no, like 1, novel no.
- Birefringence plus optical path in one LC layer gives only a few % reflectance, not ≥60% in a ≤120 nm band within 2 µm.
- Electrodes or heaters cannot be put in a banknote film.
- The real LC route, a cholesteric film, is prior art and is capped near 50% for unpolarised light.
- Prior art: Leonhard Kurz, US7862880 "Film comprising a polymer layer" (priority 2004; cholesteric layer as a security feature), https://patents.google.com/patent/US7862880

**3. Magnetoactive (MR-fluid) gripper.** Physics 2, brief no, like 1, novel no.
- Bingham "tack" adhesion of MR fluid is real: ~7.3 kPa on glass in Wiltsie's 2012 MIT thesis.
- MR oil in direct contact with a wafer is gross contamination, so it fails the residue-free brief.
- Prior art: Lanzetta & Iagnemma, "Gripping by controllable wet adhesion using a magnetorheological fluid," CIRP Annals 62 (2013); Wiltsie, MIT SM thesis 2012, https://dspace.mit.edu/handle/1721.1/78191

**4. EAP drag film (airliner).** Physics 1, brief no, like 1, novel no.
- At cruise, u_τ ≈ 6.5 m/s and the viscous length is ≈ 5 µm. Optimal spanwise forcing has T+ ≈ 100, i.e. ~12 kHz with wall velocities of several u_τ, which an EAP film cannot supply.
- Switching between "smooth" and "textured" is just riblets with actuators added.
- The brief requires a passive micro-replicated film.
- Prior art: Gouder, Potter & Morrison, "Turbulent friction drag reduction using electroactive polymer and electromagnetically driven surfaces," Exp. Fluids 54 (2013), https://spiral.imperial.ac.uk/entities/publication/0a63308b-dc92-42c9-92ef-5f589e360790

**5. Thermally induced airflow radome.** Physics 0, brief borderline, like 1, novel unsure.
- Natural-convection air speeds are 0.1-0.5 m/s. That gives ~1e-7 N of drag on a 1.5 mm drop, against ~5e-5 N of contact-angle-hysteresis pinning: about 500× short.
- It relies on solar heating during rain.
- Prior art: unverified. Benchmark solution: superhydrophobic radome coatings (Wei et al., Nat. Commun. 2023).

**6. Capillary-retained liquid layer (wind blade).** Physics 0, brief borderline, like 1, novel no.
- Any liquid is ≥50× more viscous than air, so it cannot "reduce effective viscosity" of an air boundary layer. It points the wrong way and would be stripped off at 70 m/s.
- Prior art: liquid-infused drag reduction in water, Rosenberg, Van Buren, Fu & Smits, Phys. Fluids 28, 015103 (2016), https://collaborate.princeton.edu/en/publications/turbulent-drag-reduction-over-air-and-liquid-impregnated-surfaces/

**7. Thermally actuated hydrophobic radome.** Physics 1, brief yes, like 2, novel no (possible application gap).
- Thermal switching from superhydrophilic to superhydrophobic is real: PNIPAAm on a rough substrate.
- Leidenfrost is misnamed.
- Holding a rain-washed surface above ~32 °C needs ~1 kW/m².
- Impact robustness at 4 m/s is unproven, and a permanently superhydrophobic coating makes the switch pointless.
- Prior art: Sun et al., "Reversible switching between superhydrophilicity and superhydrophobicity," Angew. Chem. 43 (2004), https://typeset.io/pdf/reversible-switching-between-superhydrophilicity-and-299eahb4uf.pdf

**8. Capillary-driven self-cleaning PV glass.** Physics 1, brief no, like 1, novel no.
- Capillary channels wet the glass, the opposite of the brief's 150° non-wetting target.
- Net transport to the edge comes from gravity, not capillarity.
- Wetting-sheet self-cleaning is a product.
- Prior art: Pilkington Activ (2001), https://www.pilkington.com/en/global/knowledge-base/glass-technology/glass-in-buildings/glass-that-cleans-itself

**9. SMA dynamic surface (wind blade).** Physics 0, brief borderline, like 1, novel no.
- At 70 m/s over 1.5 m, u_τ ≈ 2.5 m/s and the viscous length is ≈ 6 µm, so T+ = 100 means ~4 kHz.
- SMA cycles at ~1-10 Hz, more than 100× too slow.
- Static riblets already give a few %, and 3M films have been tested on blades.
- Prior art: Boeing, US9545996 "Shape memory riblets" (priority 2009), https://patents.google.com/patent/US9545996

**10. MSMA hexagonal gripper.** Physics 0, brief borderline, like 1, novel no.
- A magnetic-shape-memory shape change creates no attractive force on non-magnetic Si or glass. It is a stiff metal, so it cannot conform for van der Waals contact either.
- Prior art: ETO Magnetic, US10695914 "Gripper device" (priority 2014), https://patents.google.com/patent/US10695914

**11. SMA adhesion pads (spacecraft).** Physics 0, brief borderline, like 1, novel no.
- Conforming then recovering gives no normal attachment to a flat painted panel.
- "Thermal expansion" is the wrong effect.
- Prior art: Lu et al., "A novel design of a parallel gripper actuated by a large-stroke shape memory alloy actuator," Int. J. Mech. Sci. 159 (2019), on-orbit capture, https://peeref.com/works/18409162

**12. Heated radome above dew point.** Physics 0, brief yes, like 1, novel no.
- Staying above dew point stops condensation and ice, not falling rain.
- Evaporating 10 mm/h of rain needs ~6 kW/m².
- Prior art: Hazeltine, US4999639 "Radome having integral heating and impedance matching elements" (1989; de-icing), https://patents.google.com/patent/US4999639

**13. Shape-shifting SMA radome surface.** Physics 0, brief borderline, like 1, novel unsure.
- An SMA (metal) coating is an RF reflector and would attenuate far more than the water film it is meant to prevent.
- Prior art: unverified.

**14. Pneumatic bladder floor.** Physics 1, brief borderline, like 1, novel no.
- For a pressure-stabilised panel, shear stiffness ≈ pA. At 2 bar over a 15 mm × 0.2 m section: k ≈ 4pA/L ≈ 6e3 N/m, against 2e5 N/m needed (~30× short).
- The panel is soft until inflated and needs a pump on the drone.
- Prior art: Davids et al., "Behavior of inflatable drop-stitch fabric panels subjected to bending and compression," Materials 2023, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10650755/

**15. Microfiber gecko pads (glass climbing).** Physics 2, brief yes, like 4, novel no.
- Mushroom-tip fibrillar adhesives give tens of kPa on glass at low preload.
- It meets the dry, unpowered and reusable constraints.
- Prior art: Murphy & Sitti, "Waalbot: Agile climbing with synthetic fibrillar dry adhesives," ICRA 2009 (and IEEE/ASME T-Mech 2007), https://is.mpg.de/publications/murphy2009waalbot

**16. Blue nanoporous film.** Physics 1, brief borderline, like 2, novel no.
- Rayleigh scattering (λ⁻⁴) has no peak, so it cannot meet the 80 nm bandwidth.
- The interconnected-pore sponge works only through coherent scattering, and R ≥ 0.5 in 3 µm is marginal.
- Prior art: Prum et al., "Coherent light scattering by blue feather barbs," Nature 396 (1998), https://www.nature.com/articles/23838

**17. Piezo vibration gripper.** Physics 0, brief borderline, like 1, novel no.
- Ultrasonic squeeze films are repulsive.
- Attraction in commercial wafer chucks comes from Bernoulli flow or vacuum.
- Acoustic radiation pressure is ~10-100 Pa, against 5 kPa needed.
- Prior art: ZS-Handling / Corning, US9656368 "Device for gripping substrate without contact" (2014), https://patents.google.com/patent/US9656368

**18. EAP hexagonal gripper (wafers).** Physics 1, brief borderline, like 3, novel no.
- A soft pad (E ~ 1 MPa, W = 0.05 J/m², ~1 mm contact) gives ~5 kPa of van der Waals adhesion, and actuation can peel it off. Plausible.
- Silicone transfer to wafers is the open issue.
- Prior art: Shintake et al., "Versatile soft grippers with intrinsic electroadhesion based on multifunctional polymer actuators," Adv. Mater. 28 (2016), https://infoscience.epfl.ch/record/212710/

**19. Micro-patterned EAP grippers (spacecraft).** Physics 0, brief borderline, like 2, novel no.
- Electrostriction scales with E², so "reversing the field" gives the same strain and does not release.
- The adhesion itself rests on van der Waals contact that the concept does not name.
- Prior art: Shintake et al. 2016 (above).

**20. MR fluid in a flexible membrane.** Physics 2, brief borderline, like 2, novel no.
- Demonstrated on glass: 7.1 N with the field vs 3.8 N without.
- The hold comes from passive suction, which the no-vacuum brief likely excludes.
- Prior art: Koivikko, Drotlef, Sitti & Sariola, "Magnetically switchable soft suction grippers," Extreme Mech. Lett. 44 (2021), https://is.mpg.de/publications/koivikko2021magnetically

**21. Capillary adhesion pads (glass facade).** Physics 2, brief no, like 2, novel no.
- Laplace pressure 2γ/h ≈ 144 kPa at 1 µm, far above 20 kPa.
- It violates "dry pads" and leaves residue on the facade.
- Prior art: Vogel & Steen, "Capillarity-based switchable adhesion," PNAS 107 (2010), https://pmc.ncbi.nlm.nih.gov/articles/PMC2840443

**22. Blue photonic gel.** Physics 1, brief borderline, like 1, novel no.
- Block-copolymer photonic gels do give Bragg colour, but not by "Mie scattering from chains."
- A gel swells and dries outdoors, so "never fades" fails.
- Prior art: Kang et al., "Broad-wavelength-range chemically tunable block-copolymer photonic gels," Nat. Mater. 6 (2007), https://www.nature.com/articles/nmat2032

**23. Gradient-density film.** Physics 0, brief borderline, like 1, novel unsure.
- A rigid film's internal density has no lever on wall shear stress.
- The nearest real idea, compliant coatings, has a mixed record.
- Context: "Drag reduction using compliant walls," Springer chapter, https://link.springer.com/chapter/10.1007/978-94-017-0415-1_9

**24. Oscillatory-flow heat exchanger.** Physics 2, brief borderline, like 2, novel no.
- 800 W with a 25 K inlet difference needs UA ≈ 60 W/K, which a small passive plate exchanger meets within 400 Pa.
- Actuators add power and failure modes for no gain.
- Prior art: Ye, Zhang & Wei, "A comprehensive review of pulsating flow on heat transfer enhancement" (2021), https://scholar.xjtu.edu.cn/en/publications/a-comprehensive-review-of-pulsating-flow-on-heat-transfer-enhance/

**25. Thermally activated adhesive pads (spacecraft).** Physics 2, brief yes, like 4, novel no (possible application gap).
- As a shape-memory-polymer dry adhesive it softens above Tg to conform at low preload, locks on cooling (≥ 0.1 MPa reported) and releases on reheating without residue.
- Prior art: Eisenhaure & Kim (Illinois), US10377922 "Composite dry adhesive…" (internally heated SMP), https://patents.google.com/patent/US10377922

**26. SMA grips (spacecraft).** Physics 0, like 1, novel no. Same failure as 11. Prior art: Lu et al. 2019.

**27. Magnetic fluid adhesion (wafers).** Physics 1, brief no, like 1, novel no.
- A liquid layer gives capillary and Stefan adhesion, but a ferrofluid's rheology barely responds to the field, so the claimed switching is weak. MR fluid is the working version.
- It contaminates the wafer.
- Prior art: Ewoldt, Tourkine, McKinley & Hosoi, "Controllable adhesion using field-activated fluids," Phys. Fluids 23 (2011), https://dspace.mit.edu/handle/1721.1/78629 ; Lanzetta & Iagnemma 2013.

**28. Hexagonal dielectric grating NIR window film.** Physics 1, brief borderline, like 2, novel no (possible application gap).
- High-contrast subwavelength gratings reach >90% broadband NIR reflection.
- At ~0.7 µm period they diffract visible light (haze) and are sensitive to polarisation and angle.
- Multilayer films already do this job.
- Prior art: Mateus, Huang, Deng, Neureuther & Chang-Hasnain, "Ultrabroadband mirror using low-index cladded subwavelength grating," IEEE PTL 16 (2004); US7304781, https://patents.google.com/patent/US7304781

**29. Vibration-induced shedding (radome).** Physics 1, brief yes, like 3, novel no (possible application gap).
- Piezo drop shedding is a product for camera covers.
- On a radome it must be driven from the rim: an electroded piezo layer across the aperture would itself block RF.
- Scaling to large panels is the development.
- Prior art: Murata UltraSonic Clearing Device (CLEPA award 2025), https://www.murata.com/en-global/news/other/other/2025/1119

**30. SMA gripping pads (spacecraft).** Physics 0, like 1, novel no. Same failure as 11. Prior art: Lu et al. 2019.

**31. Vortex-induced slip surface (PV glass).** Physics 0, brief no, like 1, novel unsure.
- "Micro-vortex slip" is not a contact-line mechanism.
- Grooves on hydrophilic glass increase wetting (Wenzel), the opposite of what is needed.
- Related: "Droplet bouncing and breakup during impact on microgrooved surface," arXiv:1708.08582.

**32. Microfiber gripping pads (spacecraft).** Physics 2, brief yes, like 3, novel no.
- It works through van der Waals contact under shear loading, not the friction/interlocking named. Friction alone needs preload that pushes the target away.
- Prior art: Jiang et al., "A robotic device using gecko-inspired adhesives can grasp and manipulate large objects in microgravity," Sci. Robot. 2 (2017), https://www.sciencenews.org/article/gecko-inspired-robot-grippers-could-grab-hold-space-junk

**33. Magnetic particle gripper (wafers).** Physics 1, brief borderline, like 2, novel no.
- "Magnetic attraction" cannot act on Si or glass.
- Field-switched adhesion of particle-filled elastomers to non-magnetic objects is real (up to 9×).
- A wafer-clean version is undeveloped.
- Prior art: Testa et al., "Switchable adhesion of soft composites induced by a magnetic field," Soft Matter 16 (2020), https://pubs.rsc.org/en/content/articlelanding/2020/sm/d0sm00626b

**34. Capillary pads with non-volatile liquid (spacecraft).** Physics 2, brief no, like 2, novel no (possible application gap).
- Ionic-liquid capillary grippers work in vacuum, and the γ/h needed (~4 kPa at 10 µm) is easy.
- Liquid left on a client spacecraft breaks the no-residue brief.
- Prior art: Amin et al., J. Micromech. Microeng. 2011 (ionic-liquid capillary gripper), https://ideaexchange.uakron.edu/mechanical_ideas/971

**35. Pneumatic stiffening panel.** Physics 1, brief borderline, like 1, novel no. Same numbers as 14. Prior art: Davids et al. 2023.

**36. Mussel-inspired coating pads.** Physics 1, brief borderline, like 2, novel no.
- Catechol chemistry bonds to glass, and the gecko-mussel hybrid lasted about 1000 cycles.
- Outdoor dirt, oxidation and the frequent detachment that climbing needs are unsolved.
- Prior art: Lee, Lee & Messersmith, "A reversible wet/dry adhesive inspired by mussels and geckos," Nature 448 (2007), https://www.nature.com/articles/nature05968

**37. Thermally responsive coating, passive (radome).** Physics 0, brief yes, like 1, novel no.
- Passive operating heat will not keep a rain-washed radome above the ~32 °C switch point (~1 kW/m² needed). The coating is therefore hydrophilic exactly when it rains: wrong direction.
- Leidenfrost would need >150 °C.
- Prior art: Sun et al. 2004.

**38. Tapered wedge membrane (underwater O₂ window).** Physics 0, brief borderline, like 1, novel unsure.
- Bernoulli and "pressure waves" have no bearing on diffusive flux or flooding.
- Flooding is set by Laplace breakthrough pressure 4γcosθ/d (~MPa at 30 nm, so easily met by any hydrophobic membrane).
- The 1e-3 m/s mass-transfer coefficient needed is limited by the water-side boundary layer, which a taper does not address.
- Related: Kishi et al., Front. Bioeng. Biotechnol. 2020 (water-entry pressure of gas membranes), https://www.frontiersin.org/article/10.3389/fbioe.2020.00978/full

**39. SMA wire grips (spacecraft).** Physics 0, like 1, novel no. Same failure as 11, 26 and 30. Prior art: Lu et al. 2019.
