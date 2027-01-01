# Columns of galaxies.csv

Wavelengths are in vacuum. Fluxes are in 10⁻¹⁷ erg s⁻¹ cm⁻².

| Column | Meaning |
|---|---|
| `ra_deg`, `dec_deg` | Position of the fiber, J2000. The galaxy can be up to about an arcsecond away |
| `redshift` | From the main line, heliocentric as in DESI's spectra |
| `main_line`, `main_wavelength` | The strongest line found, and where it was observed (Å) |
| `snr` | Signal-to-noise of the main line in the search |
| `line_flux`, `line_flux_err` | Flux of the main line, after `flux_correction` |
| `flux_correction` | Factor already applied to DESI's flux; see below |
| `companions` | Other lines detected above 3σ at the same redshift, in the coadded spectrum |
| `evidence` | Combined strength (Δχ²) of the companion lines. Above 16 is required; higher is safer |
| `exposures` | Number of exposures of this fiber position in the coadded spectrum |
| `survey`, `program` | `main`, or survey validation (`sv1`, `sv2`, `sv3`), and DESI's observing program |
| `exposure_list` | night/exposure/fiber of every exposure |
| `targetid` | DESI's identifier for the sky position |
| `legacy_dr10_sep_arcsec`, `legacy_dr10_rmag` | Nearest source in the Legacy Surveys within 10 arcsec, and its r magnitude (not corrected for dust). Empty: none, or, for a few, outside the imaging |
| `nearest_same_z_desi_target_arcsec` | Nearest DESI target with the same redshift, if one lies within 60 arcsec |
| `in_jordan_2026` | Name in Brian Jordan's list, [10.5281/zenodo.25664825](https://doi.org/10.5281/zenodo.25664825) |
| `euclid_dr1_sep_arcsec`, `euclid_dr1_vis_mag` | Nearest Euclid DR1 source within 1.5 arcsec and its VIS magnitude. Empty: Euclid DR1 does not cover the position. `none`: covered, no source |
| `other_redshift`, `other_redshift_source` | A redshift published for a source within 3 arcsec, from SDSS spectra, NED or SIMBAD |
| `line_width_kms` | Width (Gaussian σ) of the main line, including DESI's own resolution of roughly 40 km/s. Empty where the main line is the [O II] doublet |
| `flux_…`, `err_…` | Fluxes of [O II] 3727+3730, Hβ, [O III] 5008, Hα and [N II] 6585 at the galaxy's redshift and line width, after `flux_correction`. Blended lines were fitted together. Empty: outside the spectrum or masked |
| `sfr_msun_per_yr`, `sfr_from` | Star-formation rate from Hα (above 5σ), or else from Hβ × 2.86 (above 4σ): 5.37 × 10⁻⁴² L(Hα), Planck 2018 cosmology. No correction for dust or for light missing the fiber, so a lower limit |
| `oiii_oii_lower_limit` | Lower limit on [O III] 5008 / [O II]: the [O III] flux over the [O II] flux raised by twice its error (negative [O II] counted as zero). Given where [O III] is above 8σ and [O II] is covered |
| `high_ionization` | `yes` where that lower limit is above 4 |
| `note` | Remarks from inspection |

`Ha`, `Hb`, `Hg` are Hα, Hβ, Hγ; `OII`, `OIII4959`, `OIII5007`, `SII` are the forbidden lines of oxygen and sulfur, named by their wavelengths in air.

## The flux correction

DESI scales each spectrum up to make good the light its target loses when the fiber sits off the target. For a galaxy that happens to be under the fiber, there was no such target, so the scaling is wrong. It is usually near 1, but was above 1.5 for 38% of these galaxies and exceeded 30 in the worst, mostly for fibers stuck in place. We divide by the fiber's own factor (`FLAT_TO_PSF_FLUX` in DESI's fluxcalib files) and multiply by the median of its petal. Jordan (2026) pointed out this problem.

## What was left out

From 1,447 galaxies that passed the line and raw-image checks: 207 from the backup program, whose sky positions were not checked against deep images and often fall on ordinary cataloged galaxies; 37 found twice; 19 whose line was not confirmed, or could not be measured, in the single exposures; 4 with a line in one exposure only; 3 at redshift zero, which is gas in the Milky Way; 2 whose spectra, on inspection, show broad features in one camera and not emission lines.

## License

This table is under the [MITNC-1.1 license](../LICENSE) (`LicenseRef-MITNC-1.1`). It was measured from DESI Data Release 1, which is CC BY 4.0; see the main README for the credit it asks for.

# Columns of probable.csv

The second, less certain list (see the main README). Columns with the same name as in `galaxies.csv` mean the same. The others:

| Column | Meaning |
|---|---|
| `main_line` | `OIII5007`: a faint [O III] 5008 line whose companions support the redshift. `OII`: a resolved [O II] doublet beyond 7310 Å. `Ha`: one row from the second pass |
| `companion_p_value` | For `OIII5007` rows: the share of 300 shifted wavelengths at which the companion lines look as good as at the true ones, counting the true one (so 0.0033 is the smallest possible value). Rows up to 0.0066 are kept |
| `oii_doublet_statistic` | χ² of a single line minus χ² of an [O II] doublet fitted to the main line. Above 12 for the `OII` rows; negative for a single narrow line |
| `legacy_dr10_covered` | `no` where the position lies outside the Legacy Surveys imaging |

The line fluxes, star-formation rates and other measurements of `galaxies.csv` are not given for this list.
