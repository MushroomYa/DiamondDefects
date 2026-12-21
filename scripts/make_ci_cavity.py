import numpy as np
from ase.io import read, write
from ase import Atom

def random_point_in_sphere(center, radius, rng):
    u = rng.random()
    r = radius * u**(1/3)
    cost = 2*rng.random() - 1
    phi  = 2*np.pi * rng.random()
    theta = np.arccos(cost)
    x = r * np.sin(theta) * np.cos(phi)
    y = r * np.sin(theta) * np.sin(phi)
    z = r * np.cos(theta)
    return center + np.array([x, y, z])

def generate_clusters_resilient(
    poscar_path: str,
    number_of_extra_C: int =4,
    radius: float = 3.0,
    num_runs: int = 20,
    min_dist: float = 1.35,
    max_tries_per_atom: int = 5000,
    max_run_retries: int = 10
    ):
    # 1. Load once to find which atoms to remove
    orig    = read(poscar_path, format='vasp')
    cell    = orig.get_cell()
    center  = np.dot([0.5, 0.5, 0.5], cell)
    all_pos = orig.get_positions()
    to_rm   = [i for i,p in enumerate(all_pos)
               if np.linalg.norm(p - center) <= radius]
    N = len(to_rm)
    print(f"Removing {N} → clusters of size {N+1}, min_dist={min_dist} Å")

    for run in range(1, num_runs+1):
        lattice = None
        run_retry = 0

        while run_retry < max_run_retries:
            run_retry += 1
            atoms = read(poscar_path, format='vasp')
            for idx in sorted(to_rm, reverse=True):
                del atoms[idx]
            lattice = atoms.get_positions().copy()

            rng = np.random.default_rng()
            cluster_pos = [center]   # start with the extra C at center
            tries = 0

            # rejection sampling
            while len(cluster_pos) < N + number_of_extra_C and tries < max_tries_per_atom*(N + number_of_extra_C):
                tries += 1
                cand = random_point_in_sphere(center, radius, rng)

                # check cluster
                if any(np.linalg.norm(cand - p) < min_dist for p in cluster_pos):
                    continue
                # check lattice
                if any(np.linalg.norm(cand - p) < min_dist for p in lattice):
                    continue

                cluster_pos.append(cand)

            if len(cluster_pos) == N + number_of_extra_C:
                # success!
                cluster_pos.sort(key=lambda p: np.linalg.norm(p - center))
                for p in cluster_pos:
                    atoms.append(Atom('C', position=p))
                out = f'POSCAR_{run}.vasp'
                #write(out, atoms, format='vasp')
                #out = f'model_{run}.xyz'
                write(out, atoms, format='vasp', direct=True, sort=True)
                print(f"Run {run}: success in attempt {run_retry} (placed in {tries} tries) → {out}")
                break
            else:
                print(f" Run {run} attempt {run_retry} FAILED after {tries} tries, retrying...")

        else:
            # too many retries
            raise RuntimeError(
                f"Run {run} failed after {max_run_retries} retries; "
                "consider lowering N or min_dist."
            )

if __name__ == '__main__':
    generate_clusters_resilient(
        poscar_path='./POSCAR',
        number_of_extra_C=4,
        radius=3.0,
        num_runs=1,
        min_dist=1.2)
