# DiamondDefects

DFT dataset, machine-learned interatomic potentials (MLIPs), and defect structures for carbon
self-interstitials in diamond, accompanying the article

> X. Chang, N. G. Cherati, A. Hashemi, M. Karttunen, Á. Gali, and T. Ala-Nissila,
> "Machine-learning-driven kinetic discovery of carbon interstitial color centers in diamond".

## Repository structure

```
dataset/                      DFT reference data (extended XYZ)           -> dataset/README.md
  train.xyz.gz                  2,033 configurations (training set)
  test.xyz.gz                   107 configurations (test set)
  validation.xyz                16 relaxed defect structures (validation set)
  vasp_input/INCAR              VASP settings of all reference calculations
models/                       final MLIPs                                  -> models/README.md
  NEP/nep.txt, nep.in           NEP model (GPUMD) and training input
  MACE/MACE_final.model, mace.yaml   MACE model and training input
structures/                   PBE-relaxed C1-C8 configurations (POSCAR)    -> structures/README.md
  reported/<label>/POSCAR       16 previously reported configurations (C1a ... C6b)
  new/<label>/POSCAR            10 newly identified configurations (C2A ... C8A)
scripts/                      structure-generation code                    -> scripts/README.md
  make_ci_cavity.py             generation of the initial interstitial defect centers
```

## Quick start

```bash
git clone https://github.com/MushroomYa/DiamondDefects.git
cd DiamondDefects
gunzip -k dataset/train.xyz.gz dataset/test.xyz.gz
```

```python
from ase.io import read
from mace.calculators import MACECalculator

frames = read("dataset/train.xyz", index=":")          # 2,033 configurations
print(frames[0].get_potential_energy(), frames[0].get_forces().shape)

atoms = read("structures/new/C5A/POSCAR")               # PBE-relaxed C5A defect
atoms.calc = MACECalculator(model_paths="models/MACE/MACE_final.model", device="cpu")
print(atoms.get_potential_energy())
```

## DFT settings

VASP, PBE functional, PAW potential `PAW_PBE C 08Apr2002` (not redistributed, in accordance with the
VASP license), plane-wave cutoff 550 eV, Γ-centred k-point spacing 0.2 Å⁻¹ (KSPACING = 0.2, i.e.
3×3×3 for the 512-atom supercell), Gaussian smearing of 0.04 eV, and EDIFF = 10⁻⁶ eV.
All calculations are spin-polarized (ISPIN = 2), starting from the VASP default initial moment of
1 μB per atom without constraining the total moment. See `dataset/vasp_input/INCAR`.

## Citation

If you use these data, models, or scripts, please cite the article above.
