# Open Engineering Materials Library

**OEML · Public preview 0.1.2**

A source-linked collection of material properties for CAD, simulation and engineering software. Each entry describes a particular source and condition. Two sources describing the same alloy can legitimately disagree. OEML keeps them separate so that developers can inspect the difference.

**465 density records · 163 elastic models · 45 additional experimental observations**

[Data format](docs/FORMAT.md) · [Research gaps and developer ideas](docs/ROADMAP.md) · [Attribution and licenses](NOTICE.md) · [Contributing](CONTRIBUTING.md) · [Release notes](docs/RELEASE.md)

| Collection | Records | Elastic export | Scope |
|---|---:|---:|---|
| [Engineering metals](data/kc.json) | 100 | 100 | Alloys, grade and condition labels, selected strengths |
| [Engineering materials](data/emd.json) | 60 | 39 | Metals, polymers, ceramics, glass, wood products and composites |
| [Clear wood](data/fpl.json) | 111 | 24 | Species averages at 12% moisture, estimated L/R/T models |
| [Filament](data/fdm.json) | 194 | 0 | Feedstock density for mass estimates |

The [printed polymer observations](data/experiments.json) compare tensile, compressive and flexural stiffness from [eight open studies](data/CREDITS.md). They stay separate from the cards. A spool and a printed tensile coupon describe different things.

## Changes in v0.1.2

The [release notes](docs/RELEASE.md) explain the six withheld cards and three models downgraded to density only. Check the [change log](data/review.json) before migrating projects. Each material property now has an [evidence classification](docs/FORMAT.md#property-evidence). Open the offline browser or look up a material ID in `build/evidence.json` to see which values still need confirmation.

## Steel fatigue curves

[12 S–N curves](data/fatigue.json) from nine 42CrMo4 +QT, 51CrV4 and A37JC test series are available separately. The [fatigue guide](docs/FATIGUE.md) includes source credits, a FieldCraft development adapter and a runnable example. Stable FieldCraft 0.11.0 users can continue using the original catalogs.

## Try it locally

With Python 3.10+ and no third-party packages, run these commands from the repository root. On Windows, `py` can replace `python`.

```sh
python -m unittest discover -s tests -v
python tools/build.py
```

Open `build/Browse.html` offline. Search for Sitka spruce, select the estimated orthotropic model and compare its three Young's moduli. Filter by group or export capability. Use the source link to investigate the measurement basis.

### CAD and solver adapters

- **SolidCraft.** With the CLI installed, run `python tools/build.py --solidcraft solidcraft-cli`. This creates four separate local catalog files in `build/` named `kc.json`, `emd.json`, `fpl.json` and `fdm.json`. SolidCraft generates the revisions. The command overwrites those generated files and leaves installed libraries alone.
- **FieldCraft.** With its CLI on PATH, run `fieldcraft-cli run build/fieldcraft.json`. The batch defines 139 isotropic and 24 estimated orthotropic materials in SI units. It is an in-memory definition check. Use its commands at the start of a compatible SI model and consult `build/mapping.json` for names. It does not save a project or run a mechanical load case.
- **Other tools.** Read the four JSON bundles directly using [schema.json](schema.json). IDs are opaque and source-specific. The data also work without either CAD application.

The preview was tested with SolidCraft CLI 0.77.0 and FieldCraft CLI 0.11.0. The CLI checks verify catalog creation and material definitions. They do not validate physical performance.

## Engineering scope

Use the preview for research, software integration and preliminary comparisons. Values are representative. Material and process specifications, test method, axes, condition and safety factors must be verified for the intended application. A blank field means unknown. No strength classification, regulatory approval, design allowable or fitness for safety-critical work is implied.

The default catalog adapters export density and eligible elastic properties. Strength and thermal fields remain available for review in the source bundles. The public preview is smaller than the development collection because redistribution terms vary. The [roadmap](docs/ROADMAP.md) documents the remaining work, including experiments whose results challenged our models.

## Reuse and collaboration

Original software and original documentation use [MIT](LICENSE). Data have **source-specific terms** covering Apache-2.0, CC BY 4.0, CC0 and US government data. Read [NOTICE.md](NOTICE.md) before redistribution, including when embedding an export in another application.

Contributions can be as small as a source correction, one reproducible experiment or an adapter test. AI tools assisted with extraction, programming and drafting. Numerical checks cannot substitute for review against the original reports.
