# Dataset

| File | Configurations | Description |
|---|---|---|
| `train.xyz.gz` | 2,033 | training set |
| `test.xyz.gz` | 107 | test set |
| `validation.xyz` | 16 | relaxed defect structures, not used for training |
| `vasp_input/INCAR` | – | VASP settings of all reference calculations |

The training and test files are gzip-compressed; decompress with `gunzip -k *.xyz.gz`.

All reference data were computed with VASP and the PBE functional using the settings in
`vasp_input/INCAR` and the PAW potential `PAW_PBE C 08Apr2002` (not redistributed, in accordance
with the VASP license).

## Content

The training and test sets together contain 2,140 configurations of pristine and defective diamond
(64-, 216-, and 512-atom cells with 1-8 interstitials), split randomly into 95% training and 5% test
configurations. They were generated in five stages (Supplementary Note 1 of the article):

1. initial defect centers created by random insertion of interstitials into local voids
   (`scripts/make_ci_cavity.py`), pre-optimized and randomly perturbed, together with strained and
   pristine diamond cells;
2. configurations from heating trajectories of optimized defect centers;
3. configurations from heating trajectories of isolated interstitials (C2-C8);
4. final structures of cyclic heating-cooling simulations (candidate stable structures);
5. configurations from heating trajectories of the previously reported defects.

In stages 2, 3, and 5, configurations were selected by farthest-point sampling in a two-dimensional
principal-component projection of the structural descriptors.

The validation set contains the 16 relaxed C1-C6 configurations reported in
N. G. Cherati, A. Hashemi, and Á. Gali, Phys. Rev. Res. 8, 023088 (2026), in 512-atom supercells
with the lattice constant scaled to 3.56 Å.

## Format

Extended XYZ. Each frame gives:

- `Lattice`: cell vectors (Å)
- `species`, `pos`: atomic species and Cartesian positions (Å)
- `energy`: DFT total energy (eV)
- `forces`: atomic forces (eV/Å)
- `virial`: virial (eV), 3×3 matrix in row-major order
