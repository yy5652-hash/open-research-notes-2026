"""Run at most two guarded order-24 searches, retaining every checked DRAT."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import ctypes
import fcntl
import os
from pathlib import Path
import re
import signal
import subprocess
import threading
import time

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'runs/codex'
PY = ROOT.parents[1] / '.venv/bin/python'
CADICAL = ROOT / 'ext/MathCheck/cadical-ks-full/build/cadical'
DRAT_TRIM = ROOT / 'bin/drat-trim-up'
# Darwin PROC_PIDTASKINFO reports virtual size followed by resident size in bytes.
PROC = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
RSS_KILL = 2_350_000_000
STOP = threading.Event()


def resident_bytes(pid):
    info = (ctypes.c_uint64 * 12)()
    if PROC.proc_pidinfo(pid, 4, 0, ctypes.byref(info), ctypes.sizeof(info)):
        return info[1]
    return None


def guarded(args, log, seconds, light=False):
    deadline = time.monotonic() + seconds
    peak = 0
    with log.open('w') as output:
        command = list(map(str, args))
        if not light:
            command = ['/usr/bin/nice', '-n', '10', *command]
        child = subprocess.Popen(command, cwd=ROOT,
                                 stdout=output, stderr=subprocess.STDOUT)
        reason = None
        try:
            while (code := child.poll()) is None:
                rss = resident_bytes(child.pid)
                if rss is None and child.poll() is None:
                    reason = 'RSS_UNAVAILABLE'
                elif rss is not None:
                    peak = max(peak, rss)
                    if rss >= RSS_KILL:
                        reason = 'RSS_GUARD'
                if time.monotonic() >= deadline:
                    reason = 'TIME_LIMIT'
                if STOP.is_set():
                    reason = 'INTERRUPTED'
                if reason:
                    child.kill()
                    child.wait()
                    break
                time.sleep(0.05)
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()
        output.write(f'\nGUARD {reason or code} peak_rss_bytes={peak}\n')
    return reason or code


def line_present(path, pattern):
    with path.open() as file:
        return any(re.fullmatch(pattern, line.strip()) for line in file)


def run_type(options, kind):
    if STOP.is_set():
        return kind, WORK, 'NOT_STARTED'
    prime, cycles = map(int, kind.split('x'))
    replay = options.replay
    if options.resume_latest:
        candidates = list(WORK.glob(f'p{prime}k{cycles}-*/instance.wit'))
        if candidates:
            replay = max(candidates, key=lambda f: f.stat().st_mtime_ns)
    stamp = time.strftime('%Y%m%d-%H%M%S')
    path = WORK / f'p{prime}k{cycles}-{stamp}'
    path.mkdir()
    prefix = path / 'instance'
    cyc = ','.join([str(prime)] * cycles)
    search = [PY, '-B', ROOT / 'scripts/codex_sym_search.py', '--type', cyc,
              '--out', prefix, '--images', options.images, '--early-obstructions',
              options.early_obstructions, '--random-lex', options.random_lex]
    if replay:
        search.extend(['--resume', replay])
    status = guarded(search, path / 'search.out', options.seconds, light=options.light)
    if status:
        return kind, path, f'SEARCH_{status}'
    if not line_present(path / 'search.out', 'UNSAT'):
        return kind, path, 'SEARCH_OPEN'
    status = guarded([PY, '-B', ROOT / 'scripts/codex_verify_sym.py', prefix, '--expect-type', cyc],
                     path / 'verify.txt', options.proof_seconds, light=options.light)
    if status or not line_present(path / 'verify.txt', 'VERIFY_CODEX_OK .*'):
        return kind, path, f'CLAUSE_CHECK_{status}_FAILED'
    proof = prefix.with_suffix('.drat')
    cnf = prefix.with_suffix('.cnf')
    status = guarded([CADICAL, '-q', '--no-binary', cnf, proof],
                     path / 'solve.txt', options.proof_seconds, light=options.light)
    if status != 20 or not line_present(path / 'solve.txt', 's UNSATISFIABLE'):
        return kind, path, f'PROOF_SEARCH_{status}'
    status = guarded([DRAT_TRIM, cnf, proof], path / 'dratcheck.txt', options.proof_seconds,
                     light=options.light)
    if status or not line_present(path / 'dratcheck.txt', 's VERIFIED'):
        return kind, path, f'DRAT_CHECK_{status}_FAILED'
    return kind, path, 'CERTIFIED'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('types', nargs='+', choices=[f'{p}x{k}' for p in (2, 3)
                        for k in range(1, 24 // p + 1)])
    parser.add_argument('--workers', type=int, choices=(1, 2), default=2)
    parser.add_argument('--seconds', type=int, default=120)
    parser.add_argument('--proof-seconds', type=int, default=300)
    parser.add_argument('--images', type=int, default=2)
    parser.add_argument('--early-obstructions', type=int, default=0)
    parser.add_argument('--random-lex', type=int, default=0)
    restart = parser.add_mutually_exclusive_group()
    restart.add_argument('--replay', type=Path)
    restart.add_argument('--resume-latest', action='store_true')
    parser.add_argument('--light', action='store_true', help='Allow short probes without changing niceness')
    options = parser.parse_args()
    if options.replay and len(options.types) != 1:
        parser.error('--replay requires exactly one cycle type')
    if options.light:
        if not 0 < options.seconds <= 5 or not 0 < options.proof_seconds <= 5:
            parser.error('--light requires both time limits to be between 1 and 5 seconds')
    else:
        probe = subprocess.run(['/usr/bin/nice', '-n', '10', '/usr/bin/true'],
                               capture_output=True)
        if probe.returncode or probe.stderr:
            raise SystemExit('nice -n 10 is unavailable; long batch was not started.')
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda _sig, _frame: STOP.set())
    with (WORK / 'batch.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if not options.light and os.getloadavg()[0] > 11:
            raise SystemExit('Load is above 11; wait to launch a new batch.')
        with ThreadPoolExecutor(max_workers=options.workers) as workers:
            for kind, path, result in workers.map(lambda k: run_type(options, k), options.types):
                print(kind, path.relative_to(ROOT), result, sep='\t', flush=True)


if __name__ == '__main__':
    main()
