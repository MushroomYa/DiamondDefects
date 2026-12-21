# Models

Final MLIPs trained on `dataset/train.xyz.gz` (with `dataset/test.xyz.gz` as test set).

## NEP (`NEP/`)

- `nep.txt`: NEP4 model for GPUMD, trained for about 180,000 generations.
- `nep.in`: training input. Radial/angular cutoffs 5.0/4.0 Å, n_max = 8/8, basis size 12/8,
  l_max = 8/2/1, 100 neurons, loss weights λe = 10, λf = 1, λv = 0.1.

Use in GPUMD with `potential nep.txt` in `run.in`, or through the NEP interfaces for ASE
(e.g. `calorine`) and LAMMPS.

## MACE (`MACE/`)

- `MACE_final.model`: model after the second (SWA) training stage.
- `mace.yaml`: training input for `mace_run_train --config=mace.yaml`
  (hidden irreps 128x0e + 128x1o, r_max = 5.0 Å, 1,000 epochs, SWA with an increased energy weight
  from epoch 600).

For training, the keys `energy`, `forces`, and `virial` of the dataset were renamed to
`REF_energy`, `REF_forces`, and `REF_virials`.

```python
from mace.calculators import MACECalculator
calc = MACECalculator(model_paths="MACE_final.model", device="cuda")
```

For LAMMPS, convert the model with `mace_create_lammps_model MACE_final.model`.
