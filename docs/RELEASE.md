# OEML v0.1.2 · Property evidence and corrections

This maintenance preview addresses all 55 fields flagged during review of the [v0.1.1 release](https://github.com/sillubox-png/open-engineering-materials-library/releases/tag/v0.1.1). Five more unverified compression values duplicated tensile yield and were removed. The [change log](../data/review.json) lists the original ID, field, decision, source and replacement key where applicable.

| Collection | v0.1.1 density | v0.1.2 density | v0.1.1 elastic | v0.1.2 elastic |
|---|---:|---:|---:|---:|
| KittyCAD metals | 100 | 100 | 100 | 100 |
| EMD | 63 | 60 | 45 | 39 |
| Clear wood | 111 | 111 | 24 | 24 |
| Filament | 197 | 194 | 0 | 0 |
| Total | 471 | 465 | 169 | 163 |

## Changes that affect models

- Removed the unsupported modulus for AISI 4340 Q&T at 315 °C and conflicting Poisson ratios for alumina 99.5% and beryllium S-65. These cards still support mass estimates. The [4340 grade listing](https://www.azom.com/article.aspx?ArticleID=6772) corroborates the representative density only.
- Withheld the printed maraging steel, 316L and Ti64 models. Their inputs combined different process states or used a density bound. Remaining results appear in `reference_only` in the change log. [EOS MS1, p. 16](https://www.eos.info/05-datasheet-images/Assets_MDS_Metal/EOS_MargingSteel_MS1/Material_DataSheet_EOS_MaragingSteel_MS1_en.pdf#page=16) and [EOS Ti64, pp. 6-7](https://www.eos.info/var/assets/03_system-related-assets/material-related-contents/metal-materials-and-examples/metal-material-datasheet/titan/ti64/material_datasheet_eos_titanium_ti64_grade5_en_web.pdf#page=6) support the distinctions between print directions, simple means and a lower bound. No mean represents an allowable for either orientation.
- Withheld BASF Ultrafuse 316L, UltiMaker Method ABS-CF and Nylon CF Slide. The profile densities differ from [BASF's filament SDS](https://move.forward-am.com/hubfs/AES%20Documentation/Metal%20Filaments/316L/MSDS/ULTRAFUSE%C2%AE316L_11123987_SDS_GEN_00_EN_5-0_NL07.pdf#page=6), [the ABS-CF sheet](https://um-support-files.ultimaker.com/materials/1.75mm/tds/Method-ABS-CF/UltiMaker-Method-ABS-CF-TDS-v1.00.pdf#page=3) and [the Nylon CF Slide sheet](https://ultimaker.com/wp-content/uploads/2025/03/Nylon_CF_Slide-TDS-English-v1.00.pdf#page=1). Verify the exact product revision and test basis before reintroducing them. No sintered density was substituted.
- Existing projects retain their old assignments. Rebuild in a clean folder and check each assignment before replacing an older catalog. The change log identifies withheld IDs. SolidCraft revisions can change. Keep the prior files for reproducibility.

## Reference data

Of the original 55 flags, 43 fields were removed, ten were reclassified and two retained with a better source check. Including the five additional removals, there are 60 actions. Reclassified results include observations outside the default catalog. Material IDs are stable for retained cards.

- [SCHOTT BOROFLOAT 33](https://media.schott.com/api/public/content/69b4abd8191246e3869c46c717f07b29?download=true&v=3b812f89#page=1) reports bending strength. The card now identifies BOROFLOAT 33 only. [Corning ULE 7972](https://www.corning.com/media/worldwide/csm/documents/7f674d33bf65415991f66861245349d32.pdf#page=3) reports modulus of rupture and nominal expansion with a tolerance. Neither glass carries those rupture values as direct tensile strengths.
- [DuPont's handbook, Appendix B, Table 1](https://www.dupont.com/content/dam/dupont/amer/us/en/vespel/public/documents/en/DuPont%20Vespel%C2%AE%20S%20Line%20Design%20Handbook.pdf#page=45) describes compression at 10% strain for the Vespel grades. Cast acrylic retains only an explicitly estimated compression field.
- [Aurubis Cu-ETP](https://www.aurubis.com/dam/jcr%3A46190e64-c82a-4f86-b990-a0870243bbe8/cu-etp-c11000-pna_211-sm0008_en.pdf#page=1) corroborates the existing C11000 conductivity in the soft condition. Unsupported cross-grade thermal substitutions were removed. No commercial supplier table was added.
- Unsupported tensile, compression and thermal properties were removed where the source could not establish the specified condition. No midpoint was invented from a generic range.
- The 45 polymer observations and 12 fatigue variants retain their numerical results. Each now includes evidence metadata. The fatigue adapter requires a compatible development build.

## Remaining limitations

Evidence describes traceability. It confers no material certification or clearance for unrelated reuse. The review did not independently verify every value. KittyCAD's general bibliography lacks individual metal citations. EMD depends on secondary databases, including MatWeb. The rights of those underlying sources remain a separate question. Filament profiles can contain default densities. Repeated-density screening flagged 43 retained profiles across four or more polymer labels per brand and density. The browser flags these for confirmation. Repetition alone does not establish error.

See [data conventions](FORMAT.md), [credits](../NOTICE.md) and [the roadmap](ROADMAP.md). Keep the source bundles and licenses with derivative exports. The adapter outputs use native formats. Evidence is included separately in `build/evidence.json` and in the offline explorer.
