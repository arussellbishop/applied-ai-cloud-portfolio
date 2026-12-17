"""Compare Python routing with a Boolean specification using Z3's C API."""
from ctypes import CDLL, c_void_p, c_char_p
from ctypes.util import find_library
from itertools import product
from legal_review import assess

NAMES = "date_ok verified public_scope non_exempt alert investigation disposition".split()


def specification():
    declarations = [f"(declare-const {n} Bool)" for n in NAMES]
    declarations.append("(define-fun ready () Bool (and " + " ".join(NAMES) + "))")
    mismatches = []
    for flags in product((False, True), repeat=len(NAMES)):
        date_ok, verified, scope, eligible, *fields = flags
        case = dict(provider="service", clause="6(2)(b)",
                    quality="verified" if verified else "untrusted",
                    scope_confirmed="yes" if scope else "no",
                    present="|".join(k for k, yes in zip(NAMES[4:], fields) if yes))
        decision, _ = assess(case, "2026-08-01" if date_ok else "2027-01-01",
                             "no" if eligible else "yes", "2")
        literals = [k if yes else f"(not {k})" for k, yes in zip(NAMES, flags)]
        mismatch = "(not ready)" if decision == "HUMAN_REVIEW" else "ready"
        mismatches.append("(and " + " ".join(literals) + " " + mismatch + ")")
    return "\n".join(declarations + ["(push)", "(assert ready)", "(check-sat)", "(pop)",
                                      "(assert (or " + " ".join(mismatches) + "))",
                                      "(check-sat)"])


def solve(program):
    z = CDLL(find_library("z3") or "libz3.so.4")

    def bind(name, args, output=None):
        fn = getattr(z, name)
        fn.argtypes, fn.restype = args, output
        return fn

    config = bind("Z3_mk_config", [], c_void_p)()
    ctx = bind("Z3_mk_context", [c_void_p], c_void_p)(config)
    bind("Z3_del_config", [c_void_p])(config)
    try:
        run = bind("Z3_eval_smtlib2_string", [c_void_p, c_char_p], c_char_p)
        return run(ctx, program.encode()).decode().split()
    finally:
        bind("Z3_del_context", [c_void_p])(ctx)


if __name__ == "__main__":
    program = specification()
    if solve(program) != ["sat", "unsat"]:
        raise SystemExit("Reference unreachable or mismatch detected")
    if solve(program.replace("alert investigation disposition)", "alert investigation)")) != ["sat", "sat"]:
        raise SystemExit("Failed to detect deliberate omission of disposition")
    print("128 combinations agree. Positive witness and mutation detected.")
