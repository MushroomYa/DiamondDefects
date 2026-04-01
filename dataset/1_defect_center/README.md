This code can generate defect centers by specifying their radius and the number of interstitial atoms using:

import make_ci_cavity 

iradius = 2
ic = 5

make_ci_cavity.generate_clusters_resilient(
            poscar_path = 'diamond.POSCAR',
            number_of_extra_C = ic,
            radius = iradius,
            num_runs = 10,
            min_dist = 1.2)