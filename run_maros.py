import scipy.io
from pathlib import Path
import pandas as pd
from mm_problems.mm_opt import *
import cvxpy as cp
from solvers.solvers import *
from utils import parse_maros


solve_dict_qoco = {}
solve_dict_clarabel = {}
solve_dict_moreau = {}
solve_dict_piqp = {}
directory = Path("mm_problems/MAT_Files")
for file_path in directory.iterdir():
    if file_path.is_file():
        mat = scipy.io.loadmat(file_path)
        problem_name = file_path.stem
        print(problem_name)

        # Set up CVXPY problem.
        n, m, p, P, c, A, b, G, h, l, nsoc, q = parse_maros(mat)
        x = cp.Variable(n)
        obj = cp.Minimize(0.5 * cp.quad_form(x, P, True) + c.T @ x)
        con = []
        if p > 0:
            con += [A @ x == b]
        if m > 0:
            con += [G @ x <= h]
        prob = cp.Problem(obj, con)

        # QOCO
        solve_dict_qoco[problem_name] = qoco_solve(prob, 1e-7, N=1)

        # Clarabel
        solve_dict_clarabel[problem_name] = clarabel_solve(prob, 1e-7, N=1)

        # Moreau
        solve_dict_moreau[problem_name] = moreau_solve(prob, 1e-7, N=1)

        # PIQP
        solve_dict_piqp[problem_name] = piqp_solve(prob, 1e-7, N=1)

        # Incrementally save data in case of failure.
        df_qoco = pd.DataFrame(solve_dict_qoco).T
        df_clarabel = pd.DataFrame(solve_dict_clarabel).T
        df_moreau = pd.DataFrame(solve_dict_moreau).T
        df_piqp = pd.DataFrame(solve_dict_piqp).T
        df_qoco.to_csv("results/maros/qoco.csv")
        df_clarabel.to_csv("results/maros/clarabel.csv")
        df_moreau.to_csv("results/maros/moreau.csv")
        df_piqp.to_csv("results/maros/piqp.csv")

# Save data at the end.
df_qoco = pd.DataFrame(solve_dict_qoco).T
df_clarabel = pd.DataFrame(solve_dict_clarabel).T
df_moreau = pd.DataFrame(solve_dict_moreau).T
df_piqp = pd.DataFrame(solve_dict_piqp).T
df_qoco.to_csv("results/maros/qoco.csv")
df_clarabel.to_csv("results/maros/clarabel.csv")
df_moreau.to_csv("results/maros/moreau.csv")
df_piqp.to_csv("results/maros/piqp.csv")
