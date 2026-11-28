# 1. Concept summary

**Stella Forge** is an open concept, released under Apache 2.0, for printing curved metal structures in orbit. It is at the concept stage (**TRL 1**). The v0.1 white paper was published in October 2026 [WP]. Sources are listed in [SOURCES.md](SOURCES.md).

## What it is

Stella Forge prints spherical and elliptical metal shells in hard vacuum [WP]:

- **Feedstock:** metal wire only, with no powder, flux or shielding gas.
- **Energy:** resistive (Joule) heating of the wire, combined with a low-power laser for precise melt-pool control and liquid-bridge stability.
- **Print head:** a conformal head that wraps or closely follows the curved workpiece. It has three zones in sequence: a contact **pre-heater**, a **deposition zone** and a contact **cooler**. Heat taken out by the cooler is transferred back to the pre-heater by a heat pipe, conductive path or small loop, which reduces net power demand on the solar arrays. The head travels pre-heater first, so the cooler trails over the freshly deposited bead.
- **Geometry:** curved forms only. This removes sharp corners, simplifies tool paths, reduces residual-stress concentrations and allows continuous contact between head and workpiece. Pressure vessels, habitat modules, tanks and many structural shells fit this family.

## Why now

- The UK Space Strategy (published 8 September 2026) names **In-Orbit Servicing, Assembly and Manufacturing (ISAM)** as a priority and states that "the UK will back the most commercially credible and strategically important ISAM capabilities, with a focus on building flight heritage" ([UK Space Strategy](https://www.gov.uk/government/publications/uk-space-strategy)).
- Metal printing from wire in space has been shown to work. ESA's Metal 3D Printer, built by a consortium including Airbus and Cranfield University, printed the first metal part on the ISS in 2024, using stainless-steel wire and a high-power laser ([Airbus](https://www.airbus.com/en/newsroom/stories/2024-09-behind-the-scenes-of-the-first-metal-part-to-be-3d-printed-aboard-the-iss)).
- The white paper identifies the remaining gaps as thermal management, process stability under pure vacuum, power efficiency and the ability to produce larger structural elements [WP §1]. Stella Forge is aimed at those gaps.

## What happens next (near term, TRL 1 to 4) [WP §3]

1. Open models and thermal simulations.
2. Vacuum-chamber laser-weld tests without shielding gas.
3. A vacuum-chamber breadboard of the contact head and heat-recovery path.
4. Small curved demonstrator prints, at centimetre to decimetre scale.

## Who we would like to work with

Stella Forge is looking for collaborators to take the near-term programme forward in the open: academic thermal and process modelling, vacuum-chamber and metal-additive expertise, and engineers and contributors who want to improve the models. See [05 Open source and collaboration](05-open-source-and-collaboration.md).

## Posture

Stella Forge is an **open seed, not a finished process** [WP]. All concept CAD, thermal sketches, process notes and simulation code are released under Apache 2.0 [WP §4].
