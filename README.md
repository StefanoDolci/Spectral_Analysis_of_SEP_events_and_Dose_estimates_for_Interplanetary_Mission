# Spectral Analysis of SEP Events and Dose Estimates for Interplanetary Missions

**Bachelor's Thesis in Physics** — Università degli Studi di Milano-Bicocca  
Dipartimento di Fisica "Giuseppe Occhialini"

**Author:** Stefano Dolci  
**Supervisor:** Prof. Massimo Gervasi  
**Co-supervisor:** Dott. Stefano Della Torre  
**Academic Year:** 2024/2025

---

## Overview

This repository contains the code and data for my bachelor's thesis, which estimates the **Total Ionizing Dose (TID)** in silicon due to Solar Energetic Particle (SEP) protons for interplanetary missions to Mars.

The analysis covers **8 major SEP events** spanning five solar cycles (1972–2024):

| Event | Solar Cycle | Detectors | Spectral Model |
|-------|------------|-----------|----------------|
| AUG 1972 (GLE 24) | 20 | IMP-5 + Neutron Monitors | Band function |
| OCT 1989 | 22 | GOES-7 EPS | Band function |
| OCT 2003 (Halloween Storm) | 23 | GOES-11 EPS/HEPAD + ACE EPAM | Band function |
| JAN 2005 | 23 | GOES-11 EPS/HEPAD + ACE EPAM | Band function |
| JUL 2012 (Carrington-class) | 24 | STEREO-A HET/LET | Band function |
| SEP 2017 (GLE 72) | 24 | GOES-13 EPEAD/HEPAD + ACE EPAM | Band function |
| OCT 2021 (GLE 73) | 25 | GOES-16 SGPS | Ellison-Ramaty |
| MAY 2024 (Mother's Day Storm) | 25 | GOES-18 SGPS | Ellison-Ramaty |

## Methodology

1. **Data acquisition & preprocessing** — Background subtraction using the Whitman μ+3σ threshold method, 30-min resampling
2. **Fluence calculation** — Temporal integration of net differential fluxes for each energy channel
3. **Spectral fitting** — Band function or Ellison-Ramaty model with Monte Carlo uncertainty propagation (1000 iterations)
4. **Dose calculation** — Spectral fluences passed to [SR-NIEL](https://www.sr-niel.org/) calculators for TID in Si behind 10 g/cm² Al shielding (planar and spherical geometries)
5. **Dose-fluence transfer function** — Empirical power-law D(J) = 10^a · J(>E₀)^b, validated with Leave-One-Out cross-validation
6. **Mission dose estimates** — Cumulative fluences from SAPPHIRE/SPENVIS combined with D(J) for various mission scenarios
7. **Radial scaling** — Analytical Hohmann orbit scaling and SOLPENCO2 transport simulations

## Repository Structure

```
├── NOTEBOOK_FINALE.ipynb          # Main analysis notebook (all 8 events)
├── data/
│   ├── SEPEM_RDS_v3/              # SEPEM Reference Data Set v3 (GOES proton fluxes)
│   ├── File_scaricati_eventiSEP/  # Raw detector data (STEREO, GOES-16/18, ACE)
│   ├── Simulazioni_SRNIEL/        # SR-NIEL stopping power tables
│   ├── Simulazione_SEPEM_Hohmann_Transfer/  # SAPPHIRE/SOLPENCO2 model outputs
│   ├── JAN 2005 File/             # ACE EPAM data for JAN 2005
│   ├── OCT 2003 file/             # ACE EPAM data for OCT 2003
│   ├── SEP 2017 File1/            # ACE EPAM data for SEP 2017
│   └── CRDB_BESS_2004.csv         # GCR background (BESS 2004)
├── exports/                       # Spectral fit results and SR-NIEL inputs
│   ├── AUG1972_SRNIEL_EXPORT/
│   ├── OCT1989_SRNIEL_EXPORT_2026_usaquesto/
│   ├── JAN2005_Export_finale_2026_usare_questo/
│   ├── OCT2003_Export_finale_2026_usare_questo/
│   ├── FINAL_JUL2012_V2.1_EXPORT_usaquesto/
│   ├── EXPORT_SEP2017_FINAL_Phi_Bands_usaquesto/
│   ├── EXPORT_OCT2021_FINAL_STABLE_usaquesto/
│   ├── EXPORT_MAY2024_BAND_MODEL_FINAL_2026_usaquesto/
│   └── ...
├── requirements.txt
└── LICENSE
```

## Getting Started

```bash
git clone https://github.com/StefanoDolci/Spectral_Analysis_of_SEP_events_and_Dose_estimates_for_Interplanetary_Mission.git
cd Spectral_Analysis_of_SEP_events_and_Dose_estimates_for_Interplanetary_Mission

python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
jupyter notebook NOTEBOOK_FINALE.ipynb
```

## Key Results

For the reference scenario (spherical shielding, 10 g/cm² Al, 0.7 yr Hohmann transfer, solar maximum, 90% CL):

- **TID from SEP:** 62.1 ± 6.2 mGy
- **TID from GCR:** ~38.8 mGy
- **SEP/GCR ratio:** ~1.6 (solar max), ~0.07 (solar min)

The optimal dose-fluence transfer function uses J(>100 MeV) for spherical geometry (R² = 0.997, σ_spec = ±10%) and J(>60 MeV) for planar geometry (R² = 0.998, σ_spec = ±7.7%).

## Dependencies

- Python 3.13
- NumPy, Pandas, Matplotlib, SciPy
- netCDF4 (for GOES-16/18 data)
- xarray

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Acknowledgments

This work was carried out within the AMS-02 research group at the University of Milano-Bicocca. Dose calculations were performed using the [SR-NIEL](https://www.sr-niel.org/) platform. Mission fluence estimates were obtained from [SAPPHIRE](http://sepem.eu/) via [SPENVIS](https://www.spenvis.oma.be/).
