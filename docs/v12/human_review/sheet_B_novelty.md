# Part B: is the idea new?

Each item gives a requirement and one design idea that answers it. Numbers are in SI units.

## Item B1
**Requirement (Fog-water collector for a mountain village):** Collect drinking water from advective fog for a village with a wind-rated frame of limited size and anchor capacity.
Numbers: `{"wind_speed_m_s": 5.0, "liquid_water_content_kg_m3": 0.0003, "droplet_diameter_m": 1e-05, "fog_hours_per_day": 8.0, "drainage_efficiency": 0.7, "target_yield_L_day": 350.0, "max_mesh_area_m2": 100.0, "design_wind_speed_m_s": 33.0, "max_wind_load_N": 60000.0, "min_feature_m": 5e-05}`

**Thermally-Responsive Fog Harvester.** A collector that uses thermally responsive materials to change their surface properties in response to temperature changes, enhancing droplet collection during cooler, foggy periods.
- Action: Adjusts surface properties for optimal collection
- Effect named: Thermoresponsive materials; phenomenon: Thermal response
- Parts: Thermally responsive mesh, drainage system, temperature sensors

## Item B2
**Requirement (Near-infrared heat-mirror window film):** A transparent window film must reflect near-infrared solar radiation around 1 um to cut solar heat gain.
Numbers: `{"target_wavelength_m": 1e-06, "wavelength_tolerance_m": 5e-08, "min_peak_reflectance": 0.9, "max_total_thickness_m": 5e-06, "max_bandwidth_m": 4e-07, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.5}`

**Hexagonal Dielectric Grating.** A window film with a hexagonal dielectric grating. The grating is designed to diffract and reflect near-infrared radiation while allowing visible light to pass through. The grating's periodicity is optimized for the target wavelength.
- Action: Reflects near-infrared radiation while transmitting visible light.
- Effect named: Diffraction grating effect.; phenomenon: Diffraction.
- Parts: Transparent substrate, dielectric grating.

## Item B3
**Requirement (Glass-facade climbing inspection robot pads):** A small inspection robot must hold onto smooth glass facades without suction or power using reusable dry pads and low engagement force.
Numbers: `{"required_adhesion_pressure_Pa": 20000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 5000.0, "surface_roughness_amplitude_m": 5e-08, "min_feature_m": 2e-06}`

**Capillary Adhesion Pads.** Inspired by the capillary action in plants, these pads use a micro-patterned surface to create capillary bridges between the pad and the glass, allowing for strong adhesion through the capillary force of a thin liquid film.
- Action: Capillary adhesion to the glass surface
- Effect named: Capillary force; phenomenon: Capillary action
- Parts: Micro-patterned pad, liquid reservoir

## Item B4
**Requirement (Glass-facade climbing inspection robot pads):** A small inspection robot must hold onto smooth glass facades without suction or power using reusable dry pads and low engagement force.
Numbers: `{"required_adhesion_pressure_Pa": 20000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 5000.0, "surface_roughness_amplitude_m": 5e-08, "min_feature_m": 2e-06}`

**Microfiber-Based Adhesive Pads.** This concept utilizes microfiber pads with extremely fine fibers to create a large number of contact points, mimicking the adhesion mechanism of gecko feet. The microfibers are designed to engage with the micro-roughness of the glass surface, providing strong adhesion without suction or power.
- Action: Adhesion
- Effect named: Surface adhesion through intermolecular forces; phenomenon: Capillary forces and van der Waals interactions
- Parts: Microfiber pad, flexible backing

## Item B5
**Requirement (Avionics coolant heat-recovery core):** Transfer heat between two liquid coolant loops of an avionics bay with a short exchanger and low pressure drop.
Numbers: `{"required_duty_W": 800.0, "T_cold_in_degC": 15.0, "T_hot_in_degC": 40.0, "max_pressure_drop_Pa": 400.0, "length_cap_m": 0.6}`

**Oscillatory Flow Heat Exchanger.** Inspired by the oscillatory movements of marine organisms like jellyfish, this heat exchanger uses a series of oscillating flow paths to enhance heat transfer. The oscillations disrupt the boundary layer, leading to more efficient heat exchange.
- Action: Heat transfer between two liquid coolant loops
- Effect named: Enhanced heat transfer through boundary layer disruption; phenomenon: Oscillatory flow and boundary layer disruption
- Parts: Flow paths, actuators, control system

## Item B6
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Electroactive Polymer (EAP) Gripper.** A gripper that uses electroactive polymers that deform when an electric field is applied, creating a strong, conformal grip on the wafer or glass. The hexagonal structure ensures uniform deformation and pressure distribution.
- Action: Pick and place wafers/glass without residue
- Effect named: Electroactive polymer properties; phenomenon: Electrostriction
- Parts: Hexagonal EAP array, electrodes, power supply

## Item B7
**Requirement (Fade-proof blue structural-colour coating):** A coating for outdoor products must show a bright blue that never fades (no pigment) and remain thin.
Numbers: `{"target_wavelength_m": 4.7e-07, "wavelength_tolerance_m": 1e-08, "min_peak_reflectance": 0.5, "max_total_thickness_m": 3e-06, "max_bandwidth_m": 8e-08, "min_layer_thickness_m": 3e-08, "incident_index": 1.0, "substrate_index": 1.5}`

**Blue Photonic Gel.** A photonic gel that can be applied as a thin, flexible coating. The gel contains a network of polymer chains that scatter light at the blue wavelength, creating a bright and durable blue color.
- Action: Scatters blue light
- Effect named: Mie scattering; phenomenon: Light scattering
- Parts: Photonic gel

## Item B8
**Requirement (Residue-free gripper for wafers and display glass):** Pick and place silicon wafers / display glass in a cleanroom without vacuum and without leaving residue, releasing by peeling.
Numbers: `{"required_adhesion_pressure_Pa": 5000.0, "work_of_adhesion_J_m2": 0.05, "max_preload_pressure_Pa": 10000.0, "surface_roughness_amplitude_m": 1e-08, "min_feature_m": 1e-06}`

**Magnetic Fluid Adhesion.** A gripper that uses a thin layer of magnetic fluid on a ferromagnetic surface. The fluid forms a strong, reversible bond with the wafer/glass when a magnetic field is applied and releases when the field is removed.
- Action: Pick and place silicon wafers/display glass
- Effect named: Magnetic fluid forms a reversible bond; phenomenon: Magnetic forces
- Parts: Ferromagnetic surface, magnetic fluid, electromagnet
