---
id: tic-337134552-eclipsing-red-dwarfs
name: "TIC 337134552"
batch_count: null
short_description: "Two red dwarfs 160 light-years away that eclipse each other every 23.6 hours, with a third star beside them"
claim: "TIC 337134552 (Gaia DR4 72113570347479424), a red dwarf at 49 pc, is an eclipsing binary with a period of 0.983124 d and eclipses 14.0% and 10.3% deep in TESS. Both parts were already listed separately: Gao et al. (2025) class it as an eclipsing star with a 0.983113 d period, and Gaia DR4 lists the orbit from speeds. What this adds is the measured eclipse depths and the match between the eclipses and the Gaia speeds, and masses of about 0.40 and 0.22 solar masses from the speeds of both stars in Gaia DR4 spectra."
claim_type: measurement
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - M dwarf stars
  - Multiple stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/tic-337134552-eclipsing-red-dwarfs/figure.webp
  figure_caption: "Left and middle: the two eclipses in 2-minute TESS data from sector 42, with binned values joined up. Right: Gaia DR4 speeds of the brighter star, placed using only the eclipse timing."
coords:
  ra_deg: 34.06707
  dec_deg: 10.21801
  epoch_mjd: null
identifiers:
  - "TIC 337134552"
  - "G 4-8"
  - "Gaia DR4 72113570347479424"
  - "2MASS J02161627+1013110"
summary_rows:
  - label: "Orbital period"
    value: "0.983124 d"
    dim: "about 23.6 hours, from TESS sectors 42, 43, 70 and 71"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2457000.9519 + N x 0.983124"
    dim: "fitted time of mid-eclipse"
  - label: "Eclipse depths"
    value: "14.0% and 10.3%"
    dim: "TESS band, 2-minute data, corrected for neighbours' light by the TESS pipeline"
  - label: "Eclipse length"
    value: "about 1.0 hour"
    dim: "start to end"
  - label: "Speed swing"
    value: "56 km/s each way"
    dim: "this fit to 22 Gaia speeds; Gaia DR4 gives 55.8 +- 3.5"
  - label: "Masses"
    value: "0.40 ± 0.07 and 0.22 ± 0.03 solar masses"
    dim: "from the speeds of both stars in 23 Gaia DR4 spectra; added 2 January 2027"
  - label: "Distance"
    value: "49 pc"
    dim: "Gaia DR4 parallax 20.41 +- 0.01 mas"
  - label: "Third star"
    value: "3.2 arcsec away"
    dim: "WDS 02163+1013 (SKF 481), already known"
reproduce:
  command: null
  files:
    - path: findings/code/tic-337134552-eclipsing-red-dwarfs/gaia_two_stars.py
      label: "Two-star fit to the Gaia spectra"
    - path: findings/code/tic-337134552-eclipsing-red-dwarfs/tess_folded.csv
      label: "2-minute TESS readings within 2 hours of an eclipse, with orbital phase"
    - path: findings/code/tic-337134552-eclipsing-red-dwarfs/gaia_speeds.csv
      label: "Gaia speeds with phase set by the eclipses"
  repo: null
  data_inputs: "TESS sectors 42, 43, 70 and 71; Gaia DR4 epoch radial velocities and epoch RVS spectra"
credit:
  observed_by: "NASA TESS mission; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Eclipsing class and period: Gao et al. 2025. Orbit from speeds: Gaia DR4. Found again independently by Siddharth Bansal"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 42, 43, 70, 71; Gaia DR4"
  usage_rules: "Public data from MAST and the ESA Gaia archive"
known_check:
  date: "2026-12-30"
  sources:
    - "AAVSO VSX, ASAS-SN variables, WDS (VizieR copies)"
    - "Gaia DR3 and DR4 eclipsing binary tables; Gaia DR4 two-body orbits"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "TESS eclipsing binaries (Prsa+ 2022)"
    - "ExoFOP, DataCite, OpenAlex, Skydex"
    - "TESS periodic variable star catalogue (Gao+ 2025, J/ApJS/276/57), checked 2027-01-02"
    - "Catalog of M and M eclipsing binaries (arXiv:2508.13941) and its follow-up (arXiv:2610.22625): their candidates come from TESS sectors 1 to 26"
  result: "Gaia DR4 lists the 0.9831 d orbit from speeds alone, with no eclipses. Its mass table (nss_masses) gives 0.52 solar masses for the brighter star, estimated from its light, and at least 0.20 for the other. No earlier masses from the speeds of both stars were found (VizieR, OpenAlex, DataCite, Skydex, checked 2 January 2027). The star is also in the unvetted table 2 of Kostov+ 2025 (possible eclipsing stars picked by software, with no period). CORRECTION, 2 January 2027: an earlier version of this page said the eclipses were new. They are not. Gao et al. (2025, arXiv:2412.06175) already list this star as type EA (an eclipsing star) with a period of 0.983113 d and a class probability of 0.90. No earlier source giving the separate depths of the two eclipses, or matching them to the Gaia speeds, was found. TESS first observed this star in sector 42. SIMBAD (US mirror, checked 2026-12-31) lists the star as G 4-8, a high proper motion star with 11 papers. Going by their titles, they are catalogues of motions, nearby stars and star sizes, and a survey for late red dwarfs; their full texts have not been read. The third star beside it was already known (WDS 02163+1013). The WDS and Skiff spectral type entries do not mention eclipses."
reported_to: "not yet"
---

## Plain-language summary
Two small red stars circle each other in less than a day. Seen from here, each one passes in front of the other, so the light drops by about a seventh, then by about a tenth half a lap later. A third red star sits close beside them.

## Introduction
Pairs like this let astronomers measure the weights and sizes of small stars directly. Gaia DR4 had already found this pair from its changing speed. It did not say that the pair eclipses, but a separate catalogue of TESS variable stars (Gao et al. 2025) had already classed it as an eclipsing star with the same period.

## Methods
I measured each eclipse in TESS data from four sectors and fitted one steady rhythm. I then took the 22 usable Gaia speeds and placed them on the eclipse clock, without letting the timing move.

## Results
- **Two different eclipses.** They are 14.0% and 10.3% deep in sector 42, half a lap apart.
- **The speeds agree with the eclipses.** With the timing left free, the speeds cross their average within about 0.0003 of a lap of the deeper eclipse. None of 20,000 random rhythms between 0.5 and 1.6 days matched the speeds as well.
- **The dips come from this star system.** In sectors 42, 43 and 70 the missing light sits on the target.
- **The second star is small.** For a brighter star of 0.42 to 0.52 solar masses, the speeds give about 0.19 to 0.21 for the second one, assuming a nearly edge-on orbit.

### Masses from both stars, added 2 January 2027
The published Gaia orbit follows one star only. Gaia DR4 also released the separate spectra, so I fitted 23 of them together as two stars on a circular orbit, with the period and timing fixed by the eclipses apart from a small allowed shift.

| | Star 1 | Star 2 |
|---|---|---|
| Speed each way (km/s) | 65 ± 6 | 118 ± 8 |
| Mass (solar masses) | 0.40 ± 0.07 | 0.22 ± 0.03 |

Two moving stars improve the fit by 1,760, against at most 1,149 in 12 trials with the observation times scrambled. Made-up pairs with the same noise came back within about 3 km/s. The Gaia pipeline gives 55.8 km/s for star 1. A lower value is expected when two sets of lines are measured as one.

The masses are strictly lower limits (mass times sin^3 of the tilt), but eclipses this deep need a nearly edge-on orbit, so the true values should be only slightly higher. The two halves of the data differ by about 12 km/s for each star, in line with the errors given.

## Discussion
The brighter star comes out lighter than the 0.52 solar masses that Gaia estimates from its light, by a little under two error bars. The masses here do not rely on that estimate, but the spectra are noisy and a few sharper ones would settle it. TESS cannot separate the third star 3.2 arcsec away. The matching Gaia speeds are what tie the eclipses to the brighter star. The speeds scatter about twice as much as their listed errors.
