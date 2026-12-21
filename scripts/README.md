# Scripts

## `make_ci_cavity.py`

Generates the initial interstitial defect centers of the dataset (Supplementary Note 1 of the article).
All atoms within a spherical cavity of radius R around the center of a diamond supercell are removed,
and N + n carbon atoms (N removed atoms plus n interstitials) are re-inserted at random positions,
uniformly distributed in the cavity volume, with a minimum distance to each other and to the
surrounding lattice. One atom is always placed at the cavity center.

Requirements: `numpy`, `ase`.

```python
import make_ci_cavity

make_ci_cavity.generate_clusters_resilient(
    poscar_path="diamond.POSCAR",  # pristine diamond supercell (VASP format)
    number_of_extra_C=5,           # number of interstitials n
    radius=2,                      # cavity radius R (Å)
    num_runs=10,                   # number of independent structures
    min_dist=1.2)                  # minimum interatomic distance (Å)
```

The structures are written to `POSCAR_1.vasp`, `POSCAR_2.vasp`, ... in the working directory.
