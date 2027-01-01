# Galaxies DESI wasn't looking for

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25851303.svg)](https://doi.org/10.5281/zenodo.25851303)

**1,192 galaxies found in the "blank sky" spectra of the Dark Energy Spectroscopic Instrument (DESI), Data Release 1, with a tool to check each one yourself.**

DESI points some of its 5,000 optical fibers at empty sky, to measure the glow of the night that has to be subtracted from everything else. Now and then a faint galaxy happens to sit under one of those fibers. Its starlight is usually too weak to see, but its gas shines in a few narrow lines that stand out clearly, and their wavelengths give its distance.

![Example](figures/example.png)
*A galaxy at redshift 0.368, at a position where the Legacy Surveys list nothing within 10 arcsec. Five of its lines appear exactly where one redshift puts them.*

![Average](figures/average_spectrum.png)
*The average of the 1,175 spectra of version 1.4, each shifted to its own redshift; the strongest lines run off the top. Lines in gray were used to find the redshifts. Those in red were not, yet they appear where they should: [Ne III] at 10 times the noise, Hδ at 7, [N II] and He I at 5. With the redshifts shuffled among the galaxies, every one of them disappears.*

## Check one yourself

```
pip install -r requirements.txt
python check_galaxy.py 28.557525 25.543260              # position in degrees; downloads about 30 MB per exposure
python check_galaxy.py 28.557525 25.543260 --shift 40   # the same lines looked for 40 Å off: finds nothing
```

It works from DESI's public single-exposure spectra. Any position in [`data/galaxies.csv`](data/galaxies.csv) will do.

## How they were found

We searched about 3.3 million sky-fiber spectra for emission lines. That is not every sky fiber in the release: a file needs at least 15 sky fibers to measure its noise, and 2,672 files (18,896 sky fibers, about 0.5%) had fewer and were skipped. Another 876 very small files were not read. Fibers flagged as bad, and the commissioning and special programs, were not searched either. A line enters the list if

1. it stands at least 6 times above the noise, which is measured in each file from the sky fibers themselves;
2. in the raw detector image it follows the light profile of its fiber, as real light does and most cosmic rays do not;
3. other lines appear at the wavelengths one redshift predicts, more convincingly than in at least 299 of 300 trials with those wavelengths moved;
4. it is present in the single exposures.

![Overview](figures/overview.png)

## How reliable the list is

| Test | Result |
|---|---|
| Same rule with the companion lines looked for at 40 wrong offsets | About 11 of the 1,175 should be chance matches (1%) |
| [O III] 4960/5008 flux ratio, fixed by atomic physics at 0.336 | 0.3354 ± 0.0022 from 919 galaxies, with no more scatter than the noise explains |
| Lines missing from other exposures of the same spot | 4 found, removed |
| Looking at spectra that stood out | 2 found that were not emission lines, removed (see Changes) |
| Comparison with an independent search (below) | All 23 of its galaxies found; 20 are in this list |

**What to be careful about**

- 736 of the galaxies were seen in one exposure only.
- The 1% covers chance matches between a line and its companions. Rarer problems, such as faint leaks from a bright neighboring fiber, were checked but are harder to put a number on.
- The list is not complete, and the share of galaxies missed was not measured. Do not use it for number densities.
- Galaxies with a single visible line are left out, though many more of those are probably real.
- Brightnesses assume the galaxy is centered under the fiber. It rarely is, so true values are higher.

## Have they been seen before?

Mostly yes as faint dots in the deepest images, and almost never with a measured distance.

| Checked against | Result |
|---|---|
| Legacy Surveys (DR10; DR9 in the north), the imaging DESI chose its targets from | 900 of 1,175 have no source within 1.5 arcsec |
| Euclid DR1, much deeper, covering 28 of the positions | **All 28 have a source within 1.1 arcsec** (26 within 1.0, where about 3 would be chance), at magnitudes 24.3 to 26.1. The Legacy Surveys show 27 of these 28 as empty |
| Hubble Source Catalog, covering 4 | 2 have a source within 1 arcsec |
| NED and SIMBAD | An object within 1.5 arcsec for 23, about what chance gives (18 at positions moved by 60 arcsec) |
| Redshifts in NED, SIMBAD and SDSS spectra | One spectrum, from SDSS/eBOSS: 0.87428, and ours is 0.87428. One photometric estimate: 0.844 against our 0.875 |

So these galaxies are not invisible. Where a deep enough survey has looked, it finds them, and as Euclid covers more sky it should show nearly all of them. What the list adds is their redshifts: for all but one, we found no earlier spectroscopic redshift. Catalogs that these databases do not include were not checked.

DESI picks sky positions because the Legacy Surveys show nothing there, so the first row is expected and is no sign of anything unusual.

## A few that stand out

Most of these galaxies are alike: small, with narrow lines that DESI does not resolve, weak nitrogen (detected in 9 of the 325 where it could be measured), little dust (Hα/Hβ has a median of 2.8) and no sign of an active nucleus. No two are close enough to be neighbors.

| RA, Dec (degrees) | Redshift | |
|---|---|---|
| 120.691882, +33.678912 | 0.834 | The best spectrum: [O III] 5008 at 81 times the noise, with Hβ, Hγ and [Ne III]. [O III]/[O II] is 12 ± 2, where the median of the list is 1.4. Nothing is listed at its position in the Legacy Surveys |
| 144.826442, +63.458595 | 1.191 | The most distant, with a resolved [O II] doublet, [Ne III] and Hγ |
| 141.021356, +65.512661 | 0.137 | The faintest: Hα gives 0.007 solar masses of new stars per year, and its Euclid magnitude of 25.1 means an absolute magnitude near −14 |
| 111.040113, +54.822100 | 0.872 | The most luminous in [O III] (10⁴²·³ erg/s), with lines about 160 km/s wide |
| 8.710348, +41.094504 | 0.377 | Lies 1.5° from the center of M31, behind its outer halo, and is one of the few with clear [N II] |

Galaxies with [O III]/[O II] far above the usual are studied as nearby counterparts of the first galaxies. The column `high_ionization` marks 44 of them: the ratio is above 4 even when [O II] is raised by twice its error, and in 35 of the 44 [O II] is not detected at all. Added together, their spectra show the faint [O III] 4364 line at 5 times the noise. That line measures the gas temperature, about 17,000 K (15,000 to 20,000), and with it the oxygen abundance: 12 + log(O/H) = 7.74 (7.61 to 7.91), about a ninth of the Sun's. No correction for dust was made. Neither He II 4687 nor [Ne V] 3427, which need harder radiation than young stars usually give, appears in these 44 or in any other galaxy of the list.

## A second, less certain list

`data/probable.csv` holds 445 more galaxies that did not meet the standard above. They come from detections with one clear line, most of which are noise left by the sky subtraction: the same search on spectra turned upside down finds a similar number at most wavelengths. Two kinds can still be given a redshift.

| | Number | Redshift | Why it is believed |
|---|---|---|---|
| Faint [O III] galaxies | 378 (+4 from the second pass below) | 0.16 to 0.95 | The other lines are stronger where one redshift puts them than at 299 of 300 shifted wavelengths, but their combined weight is below what the main list requires |
| [O II] galaxies | 62 | 0.98 to 1.58 | The line is a resolved [O II] doublet, at wavelengths where [O III] has left DESI's range. The main list has three galaxies beyond redshift 1 |

Three checks that do not depend on how they were chosen:

- DESI's own galaxies cluster around them at the listed redshifts: 3.4 times (2.7 to 4.2) as many neighbors as at shifted redshifts for the first kind and 7.8 times (5.0 to 11.8) for the second. The main list gives 4.2.
- Lines that played no part in the selection appear when each kind is added together: [Ne III] at 10.6 and Hδ at 6.6 times the noise in the first, [Ne III] at 7.3 and Hγ at 5.5 in the second.
- Eighteen candidates turned out to be galaxies of the main list seen again in another fiber or program. All 18 had the same redshift. They are not repeated in this table.

**How many are wrong.** For the [O III] kind, between 3% and 15%. Chance alone predicts about 13 of the 406 candidates; the [O III] 4960/5008 ratio of the sum, 0.287 ± 0.006 where atomic physics gives 0.336, suggests more. For the [O II] kind it has not been measured; a rough estimate from how often noise imitates a doublet is up to a third. Use the main list where a single wrong redshift matters.

They passed the same single-exposure tests as the main list, and the same brightness correction is applied. 361 of the 440 have no Legacy Surveys source within 1.5 arcsec. Euclid DR1 covers 11 of the positions and has a source within 1.0 arcsec of 10 of them, where about 2 would be chance; nine of the ten are fainter than magnitude 25. The Legacy Surveys show a source at 2 of these 11. They have not been compared with other catalogs, and their individual spectra have not been inspected. `check_galaxy.py` works on them too.

## A second pass

The search rejects any line with a flagged pixel next to it, because such lines are usually cosmic rays. Planting artificial galaxies in the spectra showed that this rule also costs about 30% of real galaxies, so every spectrum was searched again for those lines alone. Of 2,789 found, 78 passed the check against the raw detector images and 33 met the standard of the main list. Eleven of the 33 were already listed, all at the same redshift. The other 22 were inspected by eye: 17 are clear and were added to the main list (marked in the `note` column), and 5, whose lines are weak and sit among remnants of bright sky lines, were added to the second list. The rule was doing its job: almost everything it removes is not a galaxy.

The numbers and figures in the sections above describe the 1,175 galaxies of version 1.4. The 17 added rows do not change them noticeably. They have not been compared with NED, SIMBAD or SDSS.

## What is and is not new

**Finding galaxies in DESI's sky fibers was done first by Brian Jordan**, whose [23 emission-line galaxies](https://doi.org/10.5281/zenodo.25664825) (December 2026) come from sky fibers observed more than once. We learned of that work after our search of the main survey and before our search of the survey-validation data. The search found all 23. Three of them (EFM2-005, EFM3-008 and EFM3-009) are not in this list because they failed one of the stricter checks above. That says more about our checks than about those galaxies. The column `in_jordan_2026` marks the other 20. The brightness correction described in [`data/README.md`](data/README.md) also follows a problem he pointed out.

The idea is older than DESI. In 2016, [Shu et al.](https://arxiv.org/abs/1604.01842) ran their search for distant Lyα emitters on the blank-sky fibers of the BOSS survey as a comparison sample and reported "nine emission-line detections in the BOSS blank sky fibers". They did not publish a list of them.

DESI itself advises care here. The [DR1 paper](https://arxiv.org/abs/2503.14745) (Appendix E) notes that DESI's automatic redshift fits are overconfident for sky fibers and says: "Users should be especially cautious in any search for serendipitous targets in nominally blank sky fibers." This list does not use those automatic redshifts. Every redshift here comes from at least two emission lines that we measured ourselves, with the checks described above.

Large surveys without preselected targets, such as [HETDEX](https://arxiv.org/abs/2606.04208), find far more galaxies of this kind by design. Galaxies hidden behind other DESI targets have been searched for too, for example [distant Lyα emitters](https://arxiv.org/abs/2605.12503).

What this list adds is size and range: more sky fibers, including those observed only once, and redshifts from 0.06 to 1.19.

## Files

| | |
|---|---|
| `data/galaxies.csv` | One row per galaxy |
| `data/probable.csv` | The second, less certain list |
| `data/README.md` | What every column means |
| `check_galaxy.py` | Check a galaxy against DESI's public files |

## Changes

- **1.5, 1 January 2027.** 17 galaxies added to the main list and 5 to the second, from a second pass over the spectra (see "A second pass").
- **1.4, 31 December 2026.** Euclid DR1 columns added to `data/probable.csv`.
- **1.3, 31 December 2026.** Added `data/probable.csv`, 440 galaxies with weaker evidence, and the section describing it. The main list is unchanged.
- **1.2, 31 December 2026.** Added the columns `oiii_oii_lower_limit` and `high_ionization`, and the paragraph on those galaxies. No entries added or removed.
- **1.1, 31 December 2026.** Two entries removed (131.453699 +14.647475 and 61.324867 −9.073477, listed at redshift 0.03). On inspection their spectra show broad features in one of DESI's three cameras only, not emission lines. One more is marked doubtful in the `note` column. The 1% estimate above does not cover errors of this kind, and a few more may remain. Added: line fluxes, line widths, star-formation rates, and the comparison with Euclid and other catalogs.
- **1.0, 31 December 2026.** First release, 1,177 entries.

## How to cite

> Adkisson, M. (2026). *Galaxies found by chance in the blank-sky fibers of the Dark Energy Spectroscopic Instrument (DESI DR1)*. Zenodo. https://doi.org/10.5281/zenodo.25851303

This DOI always leads to the newest version. Version 1.5 is [10.5281/zenodo.25871471](https://doi.org/10.5281/zenodo.25871471); version 1.4 is [10.5281/zenodo.25851304](https://doi.org/10.5281/zenodo.25851304).

## Status

This is an independent analysis of public data. It has not been peer reviewed, and it is not a product of the DESI collaboration. Corrections are welcome.

The same spectra also contain meteors: see [desi-meteors](https://github.com/matthewadkisson/desi-meteors).

## License and credit

The code, tables, figures and text here are under the [MIT + No Capture License, MITNC-1.1](LICENSE). It gives everyone the freedoms of the MIT license, including commercial use, except AI companies that train on public work and then either restrict what research their public models will help with while keeping an unrestricted one, or reserve their best models for selected partners. You may use AI tools on this material for your own purposes. This is a source-available license, not an open-source one by the OSI definition.

The copy archived on Zenodo is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) instead.

The DESI spectra themselves are not covered by it. They are public under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for anyone. The tables here are measurements made from them.

Please also cite the data release: DESI Collaboration et al. 2026, *Data Release 1 of the Dark Energy Spectroscopic Instrument*, AJ 171, 285 ([arXiv:2503.14745](https://arxiv.org/abs/2503.14745)).

> This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE–AC02–05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF’s National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I’oligam Du’ag (Kitt Peak), a mountain with particular significance to the Tohono O’odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.
