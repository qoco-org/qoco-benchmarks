import cvxpy as cp
import numpy as np
import qoco
import gurobipy
import moreau
import piqp
import scipy.sparse as spa
from solvers.cvxpy_to_qoco import *
from solvers.run_generated_solver import *
from solvers.problem_size import get_problem_size
import warnings
import signal
from numpy import int32


MAX_TIME = 1200
VERBOSE = False


class TimeoutException(Exception):  # Custom exception class
    pass


def timeout_handler(signum, frame):  # Custom signal handler
    raise TimeoutException


def gurobi_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    env = gurobipy.Env()
    env.setParam("OutputFlag", False)
    env.setParam("BarConvTol", tol)
    env.setParam("BarQCPConvTol", tol)
    env.setParam("FeasibilityTol", tol)
    env.setParam("OptimalityTol", tol)
    try:
        for i in range(N):
            sol = prob.solve(verbose=VERBOSE, solver=cp.GUROBI, env=env)
            setup_time = np.minimum(prob.solver_stats.setup_time or 0, setup_time)
            solve_time = np.minimum(prob.solver_stats.solve_time, solve_time)
        if prob.status == "optimal":
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": sol,
                "iters": prob.solver_stats.num_iters,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def mosek_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    try:
        for i in range(N):
            sol = prob.solve(
                verbose=VERBOSE,
                solver=cp.MOSEK,
                mosek_params={
                    "MSK_DPAR_INTPNT_CO_TOL_PFEAS": tol,
                    "MSK_DPAR_INTPNT_CO_TOL_DFEAS": tol,
                    "MSK_DPAR_INTPNT_CO_TOL_REL_GAP": tol,
                    "MSK_DPAR_INTPNT_CO_TOL_MU_RED": tol,
                    "MSK_DPAR_OPTIMIZER_MAX_TIME": MAX_TIME,
                },
            )
            setup_time = np.minimum(prob.solver_stats.setup_time or 0.0, setup_time)
            solve_time = np.minimum(prob.solver_stats.solve_time, solve_time)

        if prob.status == "optimal":
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": sol,
                "iters": prob.solver_stats.num_iters,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def clarabel_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    try:
        for i in range(N):
            sol = prob.solve(
                verbose=VERBOSE,
                solver=cp.CLARABEL,
                tol_gap_abs=tol,
                tol_gap_rel=tol,
                tol_feas=tol,
            )
            setup_time = np.minimum(prob.solver_stats.setup_time or 0.0, setup_time)
            solve_time = np.minimum(prob.solver_stats.solve_time, solve_time)

        if prob.status == "optimal":
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": sol,
                "iters": prob.solver_stats.num_iters,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def ecos_solve(prob, tol=1e-7, N=10):
    warnings.simplefilter(action="ignore", category=FutureWarning)
    signal.signal(signal.SIGALRM, timeout_handler)
    setup_time = np.inf
    solve_time = np.inf
    try:
        for i in range(N):
            signal.alarm(MAX_TIME)
            sol = prob.solve(
                verbose=VERBOSE,
                solver=cp.ECOS,
                abstol=tol,
                reltol=tol,
                feastol=tol,
            )
            setup_time = np.minimum(prob.solver_stats.setup_time or 0, setup_time)
            solve_time = np.minimum(prob.solver_stats.solve_time, solve_time)
        if prob.status == "optimal":
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": sol,
                "iters": prob.solver_stats.num_iters,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": prob.status,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    else:
        signal.alarm(0)
    return res


def qoco_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    n, m, p, P, c, A, b, G, h, l, nsoc, q = convert(prob)

    G = G if m > 0 else None
    h = h if m > 0 else None
    A = A if p > 0 else None
    b = b if p > 0 else None

    # Cast row indices and column pointer arrays to int32.
    if P is not None:
        P.indices = P.indices.astype(int32)
        P.indptr = P.indptr.astype(int32)
    if A is not None:
        A.indices = A.indices.astype(int32)
        A.indptr = A.indptr.astype(int32)
    if G is not None:
        G.indices = G.indices.astype(int32)
        G.indptr = G.indptr.astype(int32)

    prob_qoco = qoco.QOCO()
    prob_qoco.setup(
        n,
        m,
        p,
        P,
        c,
        A,
        b,
        G,
        h,
        l,
        nsoc,
        q,
        abstol=tol,
        reltol=tol,
        verbose=VERBOSE,
    )

    for i in range(N):
        res_qoco = prob_qoco.solve()
        setup_time = np.minimum(res_qoco.setup_time_sec or 0, setup_time)
        solve_time = np.minimum(res_qoco.solve_time_sec, solve_time)
    if res_qoco.status == "QOCO_SOLVED":
        res = {
            "size": get_problem_size(prob),
            "status": res_qoco.status,
            "setup_time": setup_time,
            "solve_time": solve_time,
            "run_time": setup_time + solve_time,
            "obj": res_qoco.obj,
            "iters": res_qoco.iters,
        }
    else:
        res = {
            "size": get_problem_size(prob),
            "status": res_qoco.status,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def moreau_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    n, m, p, P, c, A, b, G, h, l, nsoc, q = convert(prob)

    # Combine equality (zero cone) and inequality (nonneg cone) rows into a single A,b stack.
    blocks = []
    rhs = []
    if p > 0:
        blocks.append(A)
        rhs.append(b)
    if m > 0:
        blocks.append(G)
        rhs.append(h)

    if len(blocks) == 0:
        A_combined = spa.csr_matrix((0, n))
        b_combined = np.zeros(0)
    else:
        A_combined = spa.vstack(blocks).tocsr()
        b_combined = np.hstack(rhs)

    if P is None:
        P_csr = spa.csr_matrix((n, n))
    else:
        # convert() returns the upper triangle of P; moreau requires the full
        # symmetric matrix.
        P_sym = P + P.T - spa.diags(P.diagonal())
        P_csr = P_sym.tocsr()

    cones = moreau.Cones(num_zero_cones=p, num_nonneg_cones=m)
    settings = moreau.Settings(
        verbose=VERBOSE,
        max_iter=200,
        time_limit=float(MAX_TIME),
        ipm_settings=moreau.IPMSettings(
            tol_gap_abs=tol,
            tol_gap_rel=tol,
            tol_feas=tol,
        ),
    )

    try:
        for i in range(N):
            solver = moreau.Solver(P_csr, c, A_combined, b_combined, cones=cones, settings=settings)
            sol = solver.solve()
            info = solver.info
            setup_time = np.minimum(info.setup_time or 0.0, setup_time)
            solve_time = np.minimum(info.solve_time, solve_time)

        status_name = info.status.name if info.status is not None else "Unsolved"
        if status_name == "Solved":
            res = {
                "size": get_problem_size(prob),
                "status": status_name,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": info.obj_val,
                "iters": info.iterations,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": status_name,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except Exception:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def piqp_solve(prob, tol=1e-7, N=10):
    setup_time = np.inf
    solve_time = np.inf
    n, m, p, P, c, A, b, G, h, l, nsoc, q = convert(prob)

    P_csc = P.tocsc() if P is not None else spa.csc_matrix((n, n))
    if p > 0:
        A_csc = A.tocsc()
        b_vec = b
    else:
        A_csc = None
        b_vec = None
    if m > 0:
        G_csc = G.tocsc()
        h_l = np.full(m, -np.inf)
        h_u = h
    else:
        G_csc = None
        h_l = None
        h_u = None
    x_l = np.full(n, -np.inf)
    x_u = np.full(n, np.inf)

    try:
        for i in range(N):
            solver = piqp.SparseSolver()
            solver.settings.verbose = VERBOSE
            solver.settings.compute_timings = True
            solver.settings.eps_abs = tol
            solver.settings.eps_rel = tol
            solver.setup(P_csc, c, A_csc, b_vec, G_csc, h_l, h_u, x_l, x_u)
            status = solver.solve()
            info = solver.result.info
            setup_time = np.minimum(info.setup_time or 0.0, setup_time)
            solve_time = np.minimum(info.solve_time, solve_time)

        status_str = str(status)
        if status_str == "Status.PIQP_SOLVED":
            res = {
                "size": get_problem_size(prob),
                "status": status_str,
                "setup_time": setup_time,
                "solve_time": solve_time,
                "run_time": setup_time + solve_time,
                "obj": info.primal_obj,
                "iters": info.iter,
            }
        else:
            res = {
                "size": get_problem_size(prob),
                "status": status_str,
                "setup_time": np.nan,
                "solve_time": np.nan,
                "run_time": np.nan,
                "obj": np.nan,
                "iters": np.nan,
            }
    except Exception:
        res = {
            "size": get_problem_size(prob),
            "status": np.nan,
            "setup_time": np.nan,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res


def qoco_custom_solve(prob, custom_solver_dir, solver_name, nruns):
    n, m, p, P, c, A, b, G, h, l, nsoc, q = convert(prob)
    if P is not None:
        P.indices = P.indices.astype(int32)
        P.indptr = P.indptr.astype(int32)
    if A is not None:
        A.indices = A.indices.astype(int32)
        A.indptr = A.indptr.astype(int32)
    if G is not None:
        G.indices = G.indices.astype(int32)
        G.indptr = G.indptr.astype(int32)
    prob_qoco = qoco.QOCO()
    prob_qoco.setup(n, m, p, P, c, A, b, G, h, l, nsoc, q)
    codegen_solved, codegen_iters, codegen_obj, runtime_sec = run_generated_qoco(
        custom_solver_dir + "/" + solver_name, nruns, P, A, G, c, b, h
    )

    if codegen_solved == 1:
        res = {
            "size": get_problem_size(prob),
            "status": "optimal",
            "setup_time": None,
            "solve_time": runtime_sec,
            "run_time": runtime_sec,
            "obj": codegen_obj,
            "iters": codegen_iters,
        }
    else:
        res = {
            "size": get_problem_size(prob),
            "status": "failed",
            "setup_time": None,
            "solve_time": np.nan,
            "run_time": np.nan,
            "obj": np.nan,
            "iters": np.nan,
        }
    return res
