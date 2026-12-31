# Attribution and reuse

OEML is an independent community project. Names and trademarks identify sources or interoperability. No supplier, publisher, agency or solver developer endorses this work. No third-party logos, standards text, installer files or complete research articles are included.

## What the repository license covers

The [MIT license](LICENSE) applies to original OEML software, schema and original project documentation to the extent the contributors hold rights. The data and attributed adaptations follow the terms below. The license badge or license detected by GitHub does not describe the whole collection. No exclusive ownership of facts is claimed.

| Files under data/ | Source and permitted basis | Changes made by OEML |
|---|---|---|
| kc.json | [KittyCAD material-properties](https://github.com/KittyCAD/material-properties/tree/61088092d5a90bcf4e0beee0c6a36783776a3a88), [Apache-2.0](licenses/Apache-2.0.txt) | Selected metal grades and conditions, filtered suspect rows, converted density and stresses, renamed keys, rounded values and added IDs. |
| emd.json | © 2026 Scott Roberts, [Engineering Materials Database](https://github.com/scroberts/Engineering-Materials-Database/tree/969155d8de5767f0d2a44c6dd7378c3dc9bae531), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [upstream notice](licenses/EMD.txt) | Extracted representative scalar values with source keys, standardized units, marked directional records and added IDs. |
| fdm.json | [UltiMaker fdm_materials](https://github.com/Ultimaker/fdm_materials/tree/701b1a6c1e07ccc374dbad7e2c1db28c081b7646), [CC0 1.0](licenses/CC0-1.0.txt) | Filtered and grouped profiles, extracted filament density and polymer labels, normalized names and units. Product marks remain with their owners. |
| fpl.json | David E. Kretschmann, USDA Forest Service, Forest Products Laboratory, [Wood Handbook, Chapter 5](https://research.fs.usda.gov/treesearch/37427), 2010, FPL-GTR-190, Tables 5–1, 5–2 and 5–3a | Selected clear-wood numerical facts, aligned species names, computed density, converted units, estimated selected elastic tensors. |
| fatigue.json and fatigue values in examples/fatigue.json | FABEST and two Metals articles, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Authors, sources and changes](docs/FATIGUE.md#attribution-and-changes) | Selected series, fitted censored data, converted equations and generated reference values. Include the relevant credits with exported commands. |
| experiments.json and CREDITS.md | © the respective authors. Eight studies under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Full credits, dates, source links and table locations](data/CREDITS.md) | Subset, transcribed and combined observations, normalized DOI links, property names and units. Adaptations in these two files use CC BY 4.0. |

**Corrections and evidence.** OEML removed or relabeled selected fields and added evidence classifications. The EMD observations retained in data/review.json carry the same Scott Roberts attribution and CC BY 4.0 terms as emd.json. References to filament profiles use the UltiMaker source above. The evidence index inherits the relevant bundle terms. Manufacturer links document comparisons and grant no additional license to supplier material.

**Wood scope.** LicenseRef-USGov is a local provenance label. The source is an official federal research chapter. The US public-domain basis covers US government works under [17 USC §105](https://uscode.house.gov/us/usc/t17/s105/). This is not a worldwide public-domain dedication. Retain the citation and check local rights if redistributing. No figures or narrative passages were copied. The compilation and estimates supplied by OEML are offered under MIT to the extent protectable.

**Source lineage.** The pinned KittyCAD README cites Beer et al., *Mechanics of Materials*, 6th ed., and Simplify3D for its collection. No separate upstream NOTICE was found in the pinned archive. EMD reference identifiers resolve in its [reference registry](https://github.com/scroberts/Engineering-Materials-Database/blob/969155d8de5767f0d2a44c6dd7378c3dc9bae531/references/index.json). The license of a compilation does not convey rights to reproduce its cited books, datasheets, figures or websites.

## Redistributing files and exports

Keep the applicable notices, attribution links and modification notes with copies. For Apache material include the license text and preserve applicable notices. For CC BY material credit the authors, identify the source, link the [license terms](https://creativecommons.org/licenses/by/4.0/legalcode), retain supplied notices, identify further changes and avoid additional restrictions. No additional terms are imposed on CC0 inputs.

The generated browser, catalog commands, mappings and solver files contain selected data from multiple sources. They inherit the relevant source terms. Keep this file, the license folder and the source records together. Solver-generated provenance labels such as LicenseRef-User-Provided describe import mechanics. They do not replace the per-source notices. Solver programs are separately licensed and are not distributed.

This review covers the identified snapshots and license statements. It does not certify every upstream right or the accuracy of reported measurements. Please open a rights issue with the affected ID, source, applicable terms and requested remedy if a record requires correction or removal.
