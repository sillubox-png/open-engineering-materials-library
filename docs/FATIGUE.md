# Steel fatigue curves

[Download the S–N data](../data/fatigue.json) · [FieldCraft example](../examples/fatigue.json) · [Python adapter](../tools/fatigue.py)

The 12 curves represent nine test series. Each describes fully reversed loading (R = −1). Use the specimen geometry, surface, heat treatment and loading mode to choose a curve. OEML never assigns one by alloy name alone.

| IDs | Test conditions | Fits |
|---|---|---|
| FAB005, FAB006, FAB007, FAB008, FAB016, FAB110 | 42CrMo4 +QT, heat T46157, smooth axial coupons | Six Basquin medians |
| FAB005_table, FAB008_table, FAB016_table | Same specimens as their corresponding FAB series | Three alternative bilinear medians |
| 51CrV4_ax150 | Quenched and tempered, polished, axial, 150 Hz | One published Basquin fit with high scatter |
| A37JC_RD, A37JC_TD | Retired girder steel, rolling and transverse directions, rotating bending | Two published mean curves for comparison |

## FieldCraft

The [development CLI](https://github.com/tangency-labs/fieldcraft/blob/816c23823f9033b697a283b21a0535a923a6a58e/docs/manual/structural/fatigue.md) supports these commands. The 0.11.0 stable CLI lacks them. Check for model.material.fatigue in the output of `fieldcraft-cli commands`. The standard OEML catalogs remain independent.

Run from the repository root with Python 3.10+ and a compatible CLI on PATH.

```sh
python tools/fatigue.py
python tools/fatigue.py --curve FAB110 --material Steel --unit MPa --output attach.json
fieldcraft-cli run examples/fatigue.json --results
```

The example is self-contained. Its bar has illustrative elastic properties of 200 GPa and Poisson ratio 0.30. A 0.1% reference strain and scale 2.5 give a fully reversed amplitude of 500 MPa. Expect about **870,257 cycles** at the critical node. The development CLI at 816c238 reproduced all 34 reference checks in both unit systems.

For your own model, insert the command inside the generated array after creating the named material. Choose Pa for SI models. Supply separate, matching material strengths before solving when needed for mean stress corrections or static checks. The adapter only attaches the fatigue law. Follow the example's linear static solve, model.fatigue.set and results.fatigue commands. Retain the credits below with exported commands.

## Interpretation

- Stress is amplitude in MPa, half the stress range. N counts cycles to failure. FieldCraft Basquin coefficients use S = C (2N)^b. A published S = A N^b becomes C = A / 2^b. Tables interpolate linearly in log stress and log cycles.
- `series` links alternate fits. `checks_MPa_cycles` contains numerical regression checks. `tested_amplitude_MPa` gives the observed stress interval where available. Check it manually before extrapolating. The 51CrV4 check points do not establish its experimental limits.
- A run-out means the specimen survived until testing stopped. Median fits can be sensitive to sparse data, especially near a knee. These curves supply no guaranteed endurance limit, survival probability or design allowable. Numerical agreement establishes adapter compatibility only.
- FieldCraft scales one linear static solution proportionally. Its Goodman correction ignores beneficial compressive means. Avoid counting a meshed stress concentration twice. Rotating bending and axial data are not interchangeable.

## Attribution and changes

The data, including derived coefficients and the associated numerical example values, are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep the applicable author credits, links, license and modification notes and indicate further changes. No endorsement is implied.

- **FAB series** — [The FABEST database](https://doi.org/10.5281/zenodo.23603840), Jan Papuga, Martin Matusu, Łukasz Pejkowski, Jiří Čapek, Frantisek Fojtik, Martin Nesládek, Koenraad Janssens, Miguel Muniz-Calvente, Diego Díaz Salamanca, Aleksander Karolczuk, Antonín Trefil, Vladimir Mara, Radim Halama, Michal Kořínek, Tugce Tezel, Piotr Swacha and Jan Křepela. OEML selected fully reversed axial series from FAB_v20261023.xlsm, fitted log-life medians with right-censored run-outs and converted alternate fits to three-point tables. FAB110 strengths are from the associated certificate.
- **51CrV4** — © 2025 Vítor M. G. Gomes, Felipe K. Fiorentin, Rita Dantas, Filipe G. A. Silva, José A. F. O. Correia and Abílio M. P. de Jesus, [Metals 15, 152](https://www.mdpi.com/2075-4701/15/2/152), Tables 6–7. OEML selected the 150 Hz axial regression, converted the coefficient and computed reference lives.
- **A37JC** — © 2023 Kris Hectors, Dennis Vanspeybrouck, Jelle Plets, Quinten Bouckaert and Wim De Waele, [Metals 13, 621](https://doi.org/10.3390/met13030621), equations 1–6 and Appendix A. OEML used −0.066573 for the TD exponent because the HTML of equation 1 duplicates a decimal point. Equations 2–3 support this interpretation. OEML converted both mean fits and calculated endpoint lives.

The [NRIM report](https://mdr.nims.go.jp/datasets/031e0511-628c-4ba4-a4cb-5cf52ef22c7f?locale=en) carries an In Copyright statement. Its 15 derived curves are excluded pending redistribution clearance.
