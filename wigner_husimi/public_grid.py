"""Run the archival Round 3 verifier with the referee's fail-closed fixes."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError("Archived grid source differs from the reviewed input")
    return source.replace(old, new)


def checked_source(folder):
    source = (ROOT / "round3_grid.cpp").read_text(encoding="utf-8")
    signature = 'extern "C" double curve_box(const int* lows,const int* highs) {'
    guard = (
        "\n    if(std::fegetround()!=FE_TONEAREST || "
        "!std::numeric_limits<double>::is_iec559)"
        "\n        return std::numeric_limits<double>::quiet_NaN();"
    )
    path = Path(folder) / "round3_grid.cpp"
    path.write_text(replace_once(source, signature, signature + guard), encoding="utf-8")
    return path


def guarded_driver():
    path = ROOT / "round3_grid.py"
    source = path.read_text(encoding="utf-8")
    edits = (
        ("str(ROOT/'round3_grid.cpp')", "str(checked_source(folder))"),
        (
            "            tag=analytic(coords,negative)",
            "            if v != v:\n"
            "                raise ArithmeticError('curve rounding mode failed')\n"
            "            tag=analytic(coords,negative)",
        ),
        (
            "        if args.chart==0:\n            from round3_vacuum",
            "        callback_errors=[]\n"
            "        def check_callback():\n"
            "            if callback_errors:\n"
            "                raise ArithmeticError('native vacuum callback failed') "
            "from callback_errors[0]\n"
            "        if args.chart==0:\n            from round3_vacuum",
        ),
        (
            "                except Exception as exc:\n"
            "                    print('analytic failure',repr(exc),flush=True)",
            "                except BaseException as exc:\n"
            "                    callback_errors.append(exc)",
        ),
        (
            "            if obj.solve_chart(0,1.,200000,2)!=1:",
            "            even_result=obj.solve_chart(0,1.,200000,2)\n"
            "            check_callback()\n"
            "            if even_result!=1:",
        ),
        (
            "            if result!=1:raise ArithmeticError",
            "            check_callback()\n"
            "            if result!=1:raise ArithmeticError",
        ),
    )
    for old, new in edits:
        source = replace_once(source, old, new)
    return compile(source, str(path), "exec"), path


if __name__ == "__main__":
    code, driver = guarded_driver()
    exec(code, {"__name__": "__main__", "__file__": str(driver), "checked_source": checked_source})
