# 39 design concepts to review

Each concept answers the requirement printed above it. Numbers are in SI units.

## Concept 1
**Requirement (Fog-water collector for a mountain village):** Collect drinking water from advective fog for a village with a wind-rated frame of limited size and anchor capacity.
Numbers: `{"wind_speed_m_s": 5.0, "liquid_water_content_kg_m3": 0.0003, "droplet_diameter_m": 1e-05, "fog_hours_per_day": 8.0, "drainage_efficiency": 0.7, "target_yield_L_day": 350.0, "max_mesh_area_m2": 100.0, "design_wind_speed_m_s": 33.0, "max_wind_load_N": 60000.0, "min_feature_m": 5e-05}`

**Thermally-Responsive Fog Harvester.** A collector that uses thermally responsive materials to change their surface properties in response to temperature changes, enhancing droplet collection during cooler, foggy periods.
- Action: Adjusts surface properties for optimal collection
- Effect named: Thermoresponsive materials; phenomenon: Thermal response
- Parts: Thermally responsive mesh, drainage system, temperature sensors

## Concept 2
**Requirement (Pigment-free green security film):** A thin, dye-free film for banknote/brand security must reflect a saturated green colour.
Numbers: `{"target_wavelength_m": 5.3e-07, "wavelength_tolerance_m": 1e-08, "min_peak_reflectance": 0.6, "max_total_thickness_m": 2e-06, "max_bandwidth_m": 1.2e-07, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.65}`

**Microchannel Liquid Crystal Film.** A film with embedded microchannels filled with a liquid crystal material. The microchannels are designed to create a specific optical path length that reflects green light. The liquid crystal can be tuned to maintain the required reflectance and bandwidth.
- Action: Reflects green light through liquid crystal tuning
- Effect named: Birefringence and optical path length modulation; phenomenon: Liquid crystal tuning
- Parts: Polymer matrix, liquid crystal, electrodes or thermal elements

## Concept 3
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magnetoactive Gripper.** A gripper that uses a magnetorheological fluid to create a strong, controllable adhesion between the gripper and the wafer or glass. The fluid's viscosity changes in response to a magnetic field, allowing for precise control over adhesion and release.
- Action: Pick and place wafers and glass
- Effect named: Bingham plastic behavior; phenomenon: Magnetorheological effect
- Parts: Magnetic field generator, fluid reservoir, gripper frame

## Concept 4
**Requirement (Skin-friction reduction film for a long-haul airliner fuselage):** Reduce turbulent skin-friction drag on a cruising airliner fuselage with a passive film that can be manufactured by micro-replication.
Numbers: `{"flow_velocity_m_s": 250.0, "kinematic_viscosity_m2_s": 3.5e-05, "reference_length_m": 20.0, "target_drag_reduction_pct": 2.0, "min_feature_m": 3e-05}`

**Electroactive Polymer Film.** An electroactive polymer film that can dynamically adjust its surface texture in response to electrical signals. The film can switch between smooth and microtextured states to optimize drag reduction based on flight conditions.
- Action: Reduces skin-friction drag
- Effect named: Dynamic surface modification; phenomenon: Electroactive polymer deformation
- Parts: Electroactive polymer film with control electronics

## Concept 5
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Thermally Induced Airflow Radome.** A radome designed with a thermal gradient that creates a natural convection current, drawing air over the surface and carrying away water droplets. The thermal gradient is maintained by a combination of solar heating and internal cooling.
- Action: Uses thermal gradients to create air currents that carry away water droplets.
- Effect named: Boussinesq approximation.; phenomenon: Thermal convection.
- Parts: Radome with thermal layers and air channels.

## Concept 6
**Requirement (Wind-turbine blade surface drag reduction):** Reduce skin-friction drag on the outer span of a wind-turbine blade to raise aerodynamic efficiency.
Numbers: `{"flow_velocity_m_s": 70.0, "kinematic_viscosity_m2_s": 1.5e-05, "reference_length_m": 1.5, "target_drag_reduction_pct": 4.0, "min_feature_m": 3e-05}`

**Capillary-Enhanced Surface Texturing.** A surface texturing technique that creates a network of capillary channels on the blade surface. These channels retain a thin layer of fluid, which reduces the effective viscosity of the boundary layer, leading to lower drag.
- Action: Reduce effective viscosity
- Effect named: Boundary layer thinning; phenomenon: Capillarity and fluid dynamics
- Parts: Textured surface with capillary channels

## Concept 7
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Thermally Actuated Hydrophobic Surface.** The radome surface is coated with a material that changes its hydrophobicity in response to temperature changes. A heating element beneath the radome can be activated to make the surface highly hydrophobic, causing water droplets to roll off.
- Action: Changes surface hydrophobicity
- Effect named: Leidenfrost effect; phenomenon: Temperature-dependent hydrophobicity
- Parts: Thermally responsive coating, heating element

## Concept 8
**Requirement (Self-cleaning cover glass for desert PV modules):** Make PV cover-glass shed rain and dew droplets (carrying dust) instead of wetting, and stay non-wetting under raindrop impact.
Numbers: `{"target_apparent_angle_deg": 150.0, "droplet_impact_speed_m_s": 6.5, "droplet_diameter_m": 0.002, "hydrostatic_head_m": 0.0, "min_feature_m": 5e-07, "min_solid_fraction": 0.05}`

**Capillary-Driven Self-Cleaning.** A cover glass with a series of micro-capillary channels that guide water droplets and dust particles to the edge of the glass, where they can be collected and removed. The capillary action is driven by the surface tension of the water.
- Action: Guides droplets and dust to the edge
- Effect named: Surface tension; phenomenon: Capillary action
- Parts: Glass cover, micro-capillary channels

## Concept 9
**Requirement (Wind-turbine blade surface drag reduction):** Reduce skin-friction drag on the outer span of a wind-turbine blade to raise aerodynamic efficiency.
Numbers: `{"flow_velocity_m_s": 70.0, "kinematic_viscosity_m2_s": 1.5e-05, "reference_length_m": 1.5, "target_drag_reduction_pct": 4.0, "min_feature_m": 3e-05}`

**Shape-Memory Alloy Actuators.** Shape-memory alloy (SMA) actuators are embedded in the blade surface, which can deform in response to temperature changes to create small, dynamic surface features that reduce skin friction drag.
- Action: Creates dynamic surface features to reduce drag
- Effect named: Dynamic surface adaptation; phenomenon: Shape memory effect
- Parts: SMA actuators and embedded heaters

## Concept 10
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magnetic Shape Memory Alloy (MSMA) Gripper.** A gripper that uses Magnetic Shape Memory Alloys (MSMAs) to change shape under magnetic fields, creating a reversible adhesion mechanism. The hexagonal cells provide structural integrity and minimize material usage.
- Action: Adheres to and releases the wafer/display glass by changing shape.
- Effect named: Magnetostriction.; phenomenon: Magnetic shape memory effect.
- Parts: Hexagonal cell array made of MSMA, magnetic field generator, control electronics.

## Concept 11
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Shape-Memory Alloy Adhesion Pads.** These pads use shape-memory alloy (SMA) elements that deform to conform to the surface when heated. The SMA elements then return to their original shape, creating a tight fit and strong adhesion without excessive preload.
- Action: Adheres to surfaces using shape-memory alloy
- Effect named: Thermal expansion and contraction; phenomenon: Shape-memory effect
- Parts: Adhesion pad, SMA elements, heating mechanism

## Concept 12
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Heated Radome Surface.** A radome with embedded heating elements that maintain the surface temperature above the dew point, preventing water droplets from adhering and forming a film, thus ensuring signal integrity.
- Action: Surface temperature is maintained above dew point.
- Effect named: Evaporation and temperature control.; phenomenon: Thermal management.
- Parts: Heated radome surface.

## Concept 13
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Shape-Shifting Surface.** The radome surface is made of a shape-memory alloy that can change its texture in response to temperature or electrical signals. When activated, the surface becomes more textured, increasing water droplet mobility and preventing film formation.
- Action: Surface texture change
- Effect named: Material deformation; phenomenon: Shape memory effect
- Parts: Shape-memory alloy coating, heating element or electrical circuit

## Concept 14
**Requirement (Floor panel for a delivery drone payload bay):** A drone payload-bay floor must carry a parcel point load stiffly while adding as little mass as possible and staying thin.
Numbers: `{"span_m": 0.4, "width_m": 0.2, "design_load_N": 300.0, "stiffness_min_N_m": 200000.0, "areal_mass_cap_kg_m2": 2.5, "thickness_cap_m": 0.015, "face_modulus_Pa": 60000000000.0, "face_strength_Pa": 600000000.0, "face_density_kg_m3": 1550.0, "min_foil_thickness_m": 2.5e-05, "min_strut_diameter_m": 0.0003}`

**Pneumatic Bladder System.** A floor panel with a network of small, thin pneumatic bladders that inflate to provide stiffness when a load is applied and deflate when unloaded. The bladders are integrated into a thin, flexible matrix to maintain low mass and thickness.
- Action: Inflates to provide stiffness
- Effect named: Pneumatic actuation for stiffness; phenomenon: Air pressure and deformation
- Parts: Bladders, flexible matrix, air supply mechanism

## Concept 15
**Requirement (Glass-facade climbing inspection robot pads):** A small inspection robot must hold onto smooth glass facades without suction or power using reusable dry pads and low engagement force.
Numbers: `{"required_adhesion_pressure_Pa": 20000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 5000.0, "surface_roughness_amplitude_m": 5e-08, "min_feature_m": 2e-06}`

**Microfiber-Based Adhesive Pads.** This concept utilizes microfiber pads with extremely fine fibers to create a large number of contact points, mimicking the adhesion mechanism of gecko feet. The microfibers are designed to engage with the micro-roughness of the glass surface, providing strong adhesion without suction or power.
- Action: Adhesion
- Effect named: Surface adhesion through intermolecular forces; phenomenon: Capillary forces and van der Waals interactions
- Parts: Microfiber pad, flexible backing

## Concept 16
**Requirement (Fade-proof blue structural-colour coating):** A coating for outdoor products must show a bright blue that never fades (no pigment) and remain thin.
Numbers: `{"target_wavelength_m": 4.7e-07, "wavelength_tolerance_m": 1e-08, "min_peak_reflectance": 0.5, "max_total_thickness_m": 3e-06, "max_bandwidth_m": 8e-08, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.5}`

**Blue Nanoporous Film.** A nanoporous film with a network of interconnected pores that scatter light at the blue wavelength, creating a bright blue color. The film is thin and robust, designed to resist fading and environmental damage.
- Action: Scatters blue light
- Effect named: Rayleigh scattering; phenomenon: Light scattering
- Parts: Nanoporous film

## Concept 17
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Piezoelectric Vibration Gripper.** This gripper uses piezoelectric actuators to generate high-frequency vibrations that create a temporary adhesive force between the gripper and the wafer or glass. The vibrations are stopped to release the material without residue.
- Action: Pick and place wafers and display glass without residue
- Effect named: Piezoelectric effect; phenomenon: Vibration-induced adhesion
- Parts: Piezoelectric elements, power supply, control system

## Concept 18
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Electroactive Polymer (EAP) Gripper.** A gripper that uses electroactive polymers that deform when an electric field is applied, creating a strong, conformal grip on the wafer or glass. The hexagonal structure ensures uniform deformation and pressure distribution.
- Action: Pick and place wafers/glass without residue
- Effect named: Electroactive polymer properties; phenomenon: Electrostriction
- Parts: Hexagonal EAP array, electrodes, power supply

## Concept 19
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Micro-patterned Electroactive Polymer Grippers.** A gripper made of electroactive polymers (EAPs) with micro-patterned surfaces. When an electric field is applied, the EAPs deform to conform to the spacecraft surface, creating a strong adhesion. The adhesion is reversible by reversing the electric field.
- Action: Deforming to grip the surface
- Effect named: Electroactive polymer actuation; phenomenon: Electrostriction
- Parts: EAP gripper, electrode, control circuit

## Concept 20
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magneto-Rheological Fluid Gripper.** A gripper that uses a magneto-rheological fluid (MRF) contained within a flexible membrane. When a magnetic field is applied, the fluid hardens, creating a strong adhesion. The field is then removed to release the wafer.
- Action: Pick and place silicon wafers/display glass
- Effect named: Magnetorheological fluid properties; phenomenon: Magneto-rheological effect
- Parts: Magnetic field generator, fluid containment system

## Concept 21
**Requirement (Glass-facade climbing inspection robot pads):** A small inspection robot must hold onto smooth glass facades without suction or power using reusable dry pads and low engagement force.
Numbers: `{"required_adhesion_pressure_Pa": 20000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 5000.0, "surface_roughness_amplitude_m": 5e-08, "min_feature_m": 2e-06}`

**Capillary Adhesion Pads.** Inspired by the capillary action in plants, these pads use a micro-patterned surface to create capillary bridges between the pad and the glass, allowing for strong adhesion through the capillary force of a thin liquid film.
- Action: Capillary adhesion to the glass surface
- Effect named: Capillary force; phenomenon: Capillary action
- Parts: Micro-patterned pad, liquid reservoir

## Concept 22
**Requirement (Fade-proof blue structural-colour coating):** A coating for outdoor products must show a bright blue that never fades (no pigment) and remain thin.
Numbers: `{"target_wavelength_m": 4.7e-07, "wavelength_tolerance_m": 1e-08, "min_peak_reflectance": 0.5, "max_total_thickness_m": 3e-06, "max_bandwidth_m": 8e-08, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.5}`

**Blue Photonic Gel.** A photonic gel that can be applied as a thin, flexible coating. The gel contains a network of polymer chains that scatter light at the blue wavelength, creating a bright and durable blue color.
- Action: Scatters blue light
- Effect named: Mie scattering; phenomenon: Light scattering
- Parts: Photonic gel

## Concept 23
**Requirement (Skin-friction reduction film for a long-haul airliner fuselage):** Reduce turbulent skin-friction drag on a cruising airliner fuselage with a passive film that can be manufactured by micro-replication.
Numbers: `{"flow_velocity_m_s": 250.0, "kinematic_viscosity_m2_s": 3.5e-05, "reference_length_m": 20.0, "target_drag_reduction_pct": 2.0, "min_feature_m": 3e-05}`

**Gradient Density Film.** A film with a gradient density that gradually changes from the surface to the bulk. This gradient helps to reduce the shear stress between the air and the surface by creating a smoother transition zone.
- Action: Reduces turbulent skin-friction drag
- Effect named: Reduced shear stress; phenomenon: Density gradient
- Parts: Polymer film with gradient density

## Concept 24
**Requirement (Avionics coolant heat-recovery core):** Transfer heat between two liquid coolant loops of an avionics bay with a short exchanger and low pressure drop.
Numbers: `{"required_duty_W": 800.0, "T_cold_in_degC": 15.0, "T_hot_in_degC": 40.0, "max_pressure_drop_Pa": 400.0, "length_cap_m": 0.6}`

**Oscillatory Flow Heat Exchanger.** Inspired by the oscillatory movements of marine organisms like jellyfish, this heat exchanger uses a series of oscillating flow paths to enhance heat transfer. The oscillations disrupt the boundary layer, leading to more efficient heat exchange.
- Action: Heat transfer between two liquid coolant loops
- Effect named: Enhanced heat transfer through boundary layer disruption; phenomenon: Oscillatory flow and boundary layer disruption
- Parts: Flow paths, actuators, control system

## Concept 25
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Thermally Activated Adhesive Pads.** A pad with a thermally sensitive adhesive that becomes tacky when heated to a specific temperature. The pad can be activated and deactivated by applying and removing heat, allowing for controlled adhesion without leaving residue.
- Action: Thermal adhesion
- Effect named: Temperature-dependent adhesion; phenomenon: Thermal activation
- Parts: Adhesive pad, heating element

## Concept 26
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Shape Memory Alloy Grips.** Uses shape memory alloy (SMA) grippers that conform to the spacecraft surface when heated. The SMA returns to its original shape when cooled, creating a strong grip without residue or excessive preload. The heating and cooling are controlled to engage and disengage the adhesion.
- Action: Adhesion to spacecraft surfaces
- Effect named: Thermal expansion and contraction; phenomenon: Shape memory effect
- Parts: SMA grippers, heating element, cooling system

## Concept 27
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magnetic Fluid Adhesion.** A gripper that uses a thin layer of magnetic fluid on a ferromagnetic surface. The fluid forms a strong, reversible bond with the wafer/glass when a magnetic field is applied and releases when the field is removed.
- Action: Pick and place silicon wafers/display glass
- Effect named: Magnetic fluid forms a reversible bond; phenomenon: Magnetic forces
- Parts: Ferromagnetic surface, magnetic fluid, electromagnet

## Concept 28
**Requirement (Near-infrared heat-mirror window film):** A transparent window film must reflect near-infrared solar radiation around 1 um to cut solar heat gain.
Numbers: `{"target_wavelength_m": 1e-06, "wavelength_tolerance_m": 5e-08, "min_peak_reflectance": 0.9, "max_total_thickness_m": 5e-06, "max_bandwidth_m": 4e-07, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.5}`

**Hexagonal Dielectric Grating.** A window film with a hexagonal dielectric grating. The grating is designed to diffract and reflect near-infrared radiation while allowing visible light to pass through. The grating's periodicity is optimized for the target wavelength.
- Action: Reflects near-infrared radiation while transmitting visible light.
- Effect named: Diffraction grating effect.; phenomenon: Diffraction.
- Parts: Transparent substrate, dielectric grating.

## Concept 29
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Vibration-Induced Shedding.** A radome with an embedded piezoelectric layer that vibrates when activated, causing water droplets to be shaken off the surface, preventing water film formation.
- Action: Shakes off water droplets
- Effect named: Piezoelectric effect; phenomenon: Vibration and surface tension
- Parts: Piezoelectric layer and control electronics

## Concept 30
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Shape-Memory Alloy Gripping Pads.** A pad made of shape-memory alloy (SMA) that can be deformed and then return to its original shape when heated, gripping the spacecraft surface in the process. The SMA pad provides a strong grip with minimal preload.
- Action: Grip the surface by shape memory
- Effect named: Thermoelastic martensitic transformation; phenomenon: Shape memory effect
- Parts: SMA pad, heating element, control electronics

## Concept 31
**Requirement (Self-cleaning cover glass for desert PV modules):** Make PV cover-glass shed rain and dew droplets (carrying dust) instead of wetting, and stay non-wetting under raindrop impact.
Numbers: `{"target_apparent_angle_deg": 150.0, "droplet_impact_speed_m_s": 6.5, "droplet_diameter_m": 0.002, "hydrostatic_head_m": 0.0, "min_feature_m": 5e-07, "min_solid_fraction": 0.05}`

**Vortex-Induced Slip Surface.** A surface with fine grooves that induce micro-vortices when water droplets impact. These vortices create a slip effect, reducing the friction between the droplet and the surface, causing the droplets to roll off quickly.
- Action: Reduces friction and promotes droplet shedding
- Effect named: Boundary layer slip; phenomenon: Micro-vortices
- Parts: Glass with micro-grooves

## Concept 32
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Microfiber Gripping Pads.** A pad made of ultra-fine microfibers with diameters less than 10 micrometers. The microfibers interlock with the microscopic surface roughness of the spacecraft, creating a strong grip with minimal preload.
- Action: Grip the surface
- Effect named: Frictional forces; phenomenon: Mechanical interlocking
- Parts: Microfiber pad, backing material

## Concept 33
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magnetic Particle Gripper.** This gripper uses a layer of magnetic particles embedded in a flexible polymer. When a magnetic field is applied, the particles align and create a strong adhesion force. The magnetic field can be reversed or removed to release the object, ensuring no residue is left behind.
- Action: Pick and place
- Effect named: Field-induced particle alignment; phenomenon: Magnetic attraction
- Parts: Base substrate, magnetic particles, polymer layer, magnetic field generator

## Concept 34
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Capillary Adhesion Pads.** These pads use a network of microchannels to create capillary forces. A thin layer of a non-volatile liquid is applied to the surface, which is drawn into the microchannels by capillary action, creating a strong but reversible adhesion.
- Action: Adhesion through capillary forces
- Effect named: Surface tension; phenomenon: Capillary action
- Parts: Porous pad, liquid reservoir

## Concept 35
**Requirement (Floor panel for a delivery drone payload bay):** A drone payload-bay floor must carry a parcel point load stiffly while adding as little mass as possible and staying thin.
Numbers: `{"span_m": 0.4, "width_m": 0.2, "design_load_N": 300.0, "stiffness_min_N_m": 200000.0, "areal_mass_cap_kg_m2": 2.5, "thickness_cap_m": 0.015, "face_modulus_Pa": 60000000000.0, "face_strength_Pa": 600000000.0, "face_density_kg_m3": 1550.0, "min_foil_thickness_m": 2.5e-05, "min_strut_diameter_m": 0.0003}`

**Pneumatic Stiffening Panel.** A thin, flexible panel that contains small, pressurized air chambers. When pressurized, the panel becomes stiff, supporting the parcel load. When depressurized, it returns to a flexible state.
- Action: Becomes stiff under pressurization to support the parcel load.
- Effect named: Pressure and material elasticity.; phenomenon: Pneumatic stiffening.
- Parts: Flexible panel, air chambers, pressure control system.

## Concept 36
**Requirement (Glass-facade climbing inspection robot pads):** A small inspection robot must hold onto smooth glass facades without suction or power using reusable dry pads and low engagement force.
Numbers: `{"required_adhesion_pressure_Pa": 20000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 5000.0, "surface_roughness_amplitude_m": 5e-08, "min_feature_m": 2e-06}`

**Mussel-Inspired Bioadhesive Coatings.** This concept uses a bioadhesive coating inspired by the sticky proteins produced by mussels to achieve strong adhesion on smooth surfaces. The coating is designed to be reusable and can be applied to a flexible substrate, allowing the robot to adhere and move with minimal force.
- Action: Adhesion through chemical bonding
- Effect named: Adhesion through molecular bonding; phenomenon: Chemical bonding and surface interactions
- Parts: Bioadhesive coating, flexible substrate, attachment mechanism

## Concept 37
**Requirement (Rain-shedding antenna radome):** Prevent a water film forming on a 5G/radar radome in rain (water films attenuate the signal).
Numbers: `{"target_apparent_angle_deg": 145.0, "droplet_impact_speed_m_s": 4.0, "droplet_diameter_m": 0.0015, "hydrostatic_head_m": 0.0, "min_feature_m": 2e-06, "min_solid_fraction": 0.1}`

**Thermally Responsive Coating.** Inspired by the thermoresponsive behavior of certain plants, this concept uses a thermally responsive coating that changes its surface energy in response to temperature changes. The coating becomes hydrophobic when heated by the radome's operational temperature, preventing water film formation.
- Action: Surface becomes hydrophobic when heated.
- Effect named: Leidenfrost effect.; phenomenon: Temperature-dependent surface energy.
- Parts: Coating layer, temperature sensor.

## Concept 38
**Requirement (Passive oxygen window for an underwater sensor):** A submerged instrument housing needs passive gas exchange through a membrane that never floods at its deployment depth.
Numbers: `{"required_flux_mol_m2_s": 0.005, "min_pore_diameter_m": 3e-08, "hydrostatic_head_m": 10.0, "delta_concentration_mol_m3": 5.0}`

**Tapered Wedge Membrane.** Inspired by the kingfisher's beak, a membrane with a tapered wedge shape that gradually reduces the cross-sectional area. This design minimizes the pressure wave build-up and enhances gas exchange while preventing water intrusion.
- Action: Reduces pressure wave build-up and enhances gas exchange.
- Effect named: Bernoulli's principle; phenomenon: Pressure wave reduction
- Parts: Tapered membrane structure

## Concept 39
**Requirement (Grasping pads for spacecraft servicing):** Grip painted/composite spacecraft surfaces in vacuum (no suction, no tape residue) with very low preload to avoid pushing the target away.
Numbers: `{"required_adhesion_pressure_Pa": 2000.0, "work_of_adhesion_J_m2": 0.03, "max_preload_pressure_Pa": 2000.0, "surface_roughness_amplitude_m": 2e-06, "min_feature_m": 1e-05}`

**Shape-Memory Alloy Grips.** These grips use shape-memory alloy (SMA) wires that deform to conform to the surface and then return to their original shape when heated, creating a firm but gentle grip. The SMA wires are activated by a low electrical current.
- Action: Adhesion through shape memory
- Effect named: Thermal expansion and contraction; phenomenon: Shape memory effect
- Parts: SMA wire grid, heating circuit
