# Structures

VASP POSCAR files of the 26 C1-C8 interstitial configurations discussed in the article, relaxed with
PBE (settings in `dataset/vasp_input/INCAR`, forces below 0.02 eV/Å) in a 4×4×4 diamond supercell with
512 + n atoms (lattice constant 3.56 Å). The first line of each POSCAR gives the PBE total energy (eV).

- `reported/`: 16 configurations reported by Cherati et al., Phys. Rev. Res. 8, 023088 (2026),
  labelled with lowercase letters (C1a, C1b, C2a-C2c, C3a-C3e, C4a, C4b, C5a, C5b, C6a, C6b).
- `new/`: 10 configurations newly identified in this work by MLIP-driven annealing simulations,
  labelled with uppercase letters (C2A, C3A, C4A, C5A, C5B, C6A, C6B, C7A, C7B, C8A).

Within each C_n family, lowercase labels are ordered by increasing energy (C_na is the most stable
previously reported configuration).
