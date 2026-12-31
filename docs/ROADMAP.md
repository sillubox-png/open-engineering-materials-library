# Research gaps and ideas for developers

The preview ships records, an offline browser, tests and two adapters. The development workspace also explored timber structures, moisture, finishing, metallurgy, fatigue and composite failure. Those studies informed the following ideas. No unfinished model is required to read the public data.

## Start with traceability

A material selector might offer **Wood → Softwoods → Sitka spruce → Clear wood, 12% moisture**. Another route could be **Metals → Alloy → Heat treatment → Product form → Thickness interval**. Preserve the source ID and condition when saving a project. Branches can show separate badges for density, elastic constants, thermal response and strength. Users should be able to inspect why a value is missing.

The preview now classifies individual properties. Priorities include row-specific citations for KittyCAD, independent checks of EMD references and measurements for filament densities. Future records should also capture test method, specimen orientation, temperature, statistical basis, uncertainty and any property-specific rights. A comparison view could flag incompatible test conditions.

## Where the public edition stops

| Area | Gap | A useful next experiment or implementation |
|---|---|---|
| Wood | Clear-wood averages and estimated tensors omit knots, grade, slope of grain and moisture history. European and Baltic records await source checks. | Publish an open set of density, L/R/T stiffness, shear and Poisson measurements on matched specimens at multiple moisture contents. |
| Structural timber | National annexes, normative tables and product approvals have separate rights. A homemade beam does not acquire a certified glulam grade. | Test a transformed-section beam calculation on openly licensed individual board measurements with adhesive and bond-line metadata. Support user-supplied national parameters. |
| Wood processing | Diffusion, creep, mechanosorption, residual drying stress, growth rings and finishing were explored locally. | Compare measured board curvature over time with predicted curvature using documented boundary conditions. Distinguish reversible swelling from permanent set. |
| Metals | Supplier additions, temperature curves and product thickness limits are incomplete or have unresolved reuse terms. | Model a heat-treated state separately from a surface layer. Record case depth, residual stress profile, hardness method and the test location. |
| Fatigue | A single endurance number cannot represent stress ratio, surface finish, size, sequence and scatter. | Define an open exchange file for failures and run-outs. Preserve stress amplitude versus range and distinguish fitted curves from individual points. Validate a rainflow postprocessor against a published load history. |
| Plastics | Print settings, conditioning, strain rate, anisotropy and fixture compliance can change apparent properties. | Link a feedstock record to separate printed specimens. Test tension, compression and bending in the same print batch. Never fill a missing static modulus with an ultrasonic result silently. |
| Laminates | First damage, stiffness loss and ultimate capacity are different endpoints. | Store ply schedules and measured stress–strain histories with crack detection method. Score first damage, modulus evolution and peak load independently. |
| CAD and solvers | The public adapters omit strength calculations, appearances, temperatures and advanced load steps. | Add a capability report with a reason for every omitted property. Round-trip a rotated orthotropic coupon and compare transverse strains to the input compliance matrix. |

## Lessons from exploratory work

The local cross-ply tests reproduced the direction of a thickness effect. A fitted law transferred poorly to a material outside its training set. The [T800S study](https://doi.org/10.3390/ma11071182) and [separate T700SC test](https://www.mdpi.com/2673-4591/51/1/34) illustrate the need to retain coupon strengths and processing history. The data available for the external test required a strength proxy.

In a separate progressive-damage exercise, stronger ply degradation improved agreement with peak loads but worsened agreement with intermediate stiffness. [NASA's IM7/8552 tests](https://ntrs.nasa.gov/citations/20240002621) provide both kinds of evidence. A solver could show the predicted damage sequence and the observed endpoint side by side. A low peak-load error alone is insufficient.

The [MTC510 contour measurements](https://www.sciencedirect.com/science/article/pii/S0263822326001121) illustrate another distinction. Classical laminate theory gives layer averages while measured local peaks can differ. The public edition does not apply manufacturing stress corrections automatically.

## Publication backlog

The development inventories contain 520 metal cards, 308 wood index entries and 203 plastic cards. These overlap earlier iterations and the preview. They are not additional public records. Standards, commercial CAE libraries, supplier tables, private correspondence, full texts, downloaded research archives and generated solver projects remain outside this repository. Where permission is unclear, a source link or an importer for a user's own licensed copy can still be useful, subject to the applicable terms.

The best next contribution is a small reproducible dataset with an explicit reuse license, documented conditions and an independent validation case.
