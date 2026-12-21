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

## Citation

If you use these data, models, or scripts, please cite:

X. Chang, N. G. Cherati, A. Hashemi, M. Karttunen, Á. Gali, and T. Ala-Nissila,
"Machine-learning-driven kinetic discovery of carbon interstitial color centers in diamond",
arXiv:2606.19600 (2026). https://doi.org/10.48550/arXiv.2606.19600

```bibtex
@article{chang2026machine,
  title   = {Machine-learning-driven kinetic discovery of carbon interstitial color centers in diamond},
  author  = {Chang, Xiaoya and Cherati, Nima Ghafari and Hashemi, Arsalan and Karttunen, Mikko and Gali, {\'A}d{\'a}m and Ala-Nissila, Tapio},
  journal = {arXiv preprint arXiv:2606.19600},
  year    = {2026},
  doi     = {10.48550/arXiv.2606.19600}
}
```
