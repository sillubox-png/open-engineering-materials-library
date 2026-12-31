# Data contract and export conventions

The material files follow [schema.json](../schema.json). Each contains a source ID, the terms for that source, a modification notice and a records array. The source URL in each record points to the underlying file or chapter. Keep the bundle metadata when splitting records. The engine converts density from kg/m³ to g/cm³ by dividing by 1,000 for SolidCraft and leaves it in kg/m³ for FieldCraft.

| Field | Interpretation |
|---|---|
| id, name, group | Stable lookup key, display label and browsing group. Preserve IDs on corrections. A new condition needs a separate record. |
| grade, condition | KittyCAD keys. Default indicates unspecified condition. |
| density_kg_m3 | Representative density. Filament density applies before printing or sintering. |
| young_GPa, poisson | Reported Young's modulus and dimensionless Poisson ratio. The adapter assumes isotropy only for eligible complete pairs. |
| directional | EMD records flagged for directional or process-dependent behavior. These are excluded from isotropic export. |
| yield_MPa, ultimate_MPa, compression_MPa | Nominal source strengths. See the upstream record for definitions and applicability. |
| conductivity_W_mK, heat_J_kgK, expansion_micro_per_K | W/(m·K), J/(kg·K) and 10⁻⁶/K. Scalar representative values only. |
| refs | Per-property reference keys in the EMD registry linked from [NOTICE](../NOTICE.md). |
| polymer | Source filament label, which may include filled feedstock. |
| specific_gravity, moisture_pct | Based on oven-dry mass and volume at 12% moisture. Estimated density equals 1,120 times specific gravity. |
| bending_modulus_MPa, rupture_MPa | Bending modulus and modulus of rupture. The latter is also used for glass. Neither represents structural grade strength. |
| estimated_LRT | Derived engineering constants. See below. |

KittyCAD values were converted from lb/in³ using 0.45359237 / 0.0254³ and from psi to MPa using 0.006894757293168. EMD density was multiplied by 1,000. Its tensile and yield strengths were converted from GPa to MPa. Source precision limits still apply. The schema describes this preview. A missing property is omitted rather than encoded as a zero.

## Property evidence

Every material property requires a matching entry in `evidence`. Keys match field names, including dotted paths such as `estimated_LRT.EL_MPa`. Each entry has a `kind`, an optional `note` and an optional `source` for the comparison. The record source and upstream EMD reference identifiers in `refs` preserve the original lineage even when a field is renamed. These categories describe how a number was obtained or checked. They do not form a confidence scale.

| Kind | Meaning |
|---|---|
| published | Reported in a publication such as the USDA handbook |
| compilation | Taken from a compiled dataset without an independent check here |
| unverified | Traceable to a record but lacking adequate property-specific support |
| profile | Slicer metadata, possibly a default |
| checked_reference | Consistent with the cited reference, which may be secondary |
| corroborated | Additional documentation supports the value at the stated precision or rounding. Check the note for condition differences |
| range_selection | Representative point within a reported range |
| estimate | Approximation or model estimate |
| derived | Calculated from other inputs |
| nominal | Nominal value subject to tolerance |
| lower_bound | Minimum only, unsuitable as an exact input |

Glass bending strength (`bending_strength_MPa`) and modulus of rupture (`rupture_MPa`) are distinct from direct tension. Compression stress at 10% strain (`compression_stress_10pct_MPa`) and estimated compression (`estimated_compression_MPa`) are separate from generic compression. Nominal expansion uses `nominal_expansion_micro_per_K`.

The [review log](../data/review.json) tracks withheld IDs, decisions, replacement fields and sources. Its `reference_only` observations stay outside both exports. Fields `orientation_mean_yield_MPa` and `orientation_mean_ultimate_MPa` summarize print directions. The field `minimum_average_density_kg_m3` records a bound. The generated `build/evidence.json` maps each active ID to evidence, source, license, reference keys and the FieldCraft alias where applicable. Native commands omit evidence metadata.

Experimental observations use `experiment` and `reported_statistic` for populated fields. Fatigue entries group the model under `fatigue.curve` with `fitted` or `published_fit`. Derived checkpoints and certificate values use `derived` and `certificate`. See the [fatigue guide](FATIGUE.md).

## Wood axes

L runs along the grain, R points radially and T follows the growth ring. OEML estimates longitudinal modulus as 1.1 times bending modulus and uses species ratios for other directional and shear moduli. These are model inputs derived from averages. The two redwood entries share ratios. Check growth conditions and the actual grain direction before use.

The first index of νij is the loading direction. The second is the transverse strain direction. The wood object contains EL, ER, ET, GLR, GRT, GTL in MPa with the suffix _MPa, plus nuLR, nuRT and nuTL. SolidCraft uses cyclic pairs LR, RT, TL. FieldCraft uses LR, LT, RT. The reciprocal νLT equals νTL × EL / ET. All exported elastic moduli are Pa. Tests check compliance stability and reciprocity.

## Experimental observations

[experiments.json](../data/experiments.json) is a separate array. The compound key is material, state, source and locator. Unit is MPa. Fields ending in _modulus describe method-specific measurements. The corresponding _sd fields describe reported standard deviations when available. Null means missing. Do not average across orientations, strain windows or fixtures. See the [study credits](../data/CREDITS.md) for shared measurements and sample conditions.
