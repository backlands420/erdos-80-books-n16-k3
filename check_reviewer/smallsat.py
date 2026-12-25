# max E with own encoding (--free) via kissat
import subprocess, os, sys
for n in map(int, sys.argv[1:]):
    E = 0; r = 'max'
    while E < n * (n - 1) // 2:
        f = '/tmp/rev80k3/cnf/free_n%d_E%d.cnf' % (n, E + 1)
        subprocess.run(['python3', '/tmp/rev80k3/myenc.py', str(n), '3', str(E + 1), '0', f, '--free'], check=True)
        r = subprocess.run([os.path.expanduser('~/w/80/tools/kissat'), '-q', f], capture_output=True).returncode
        if r != 10: break
        E += 1
    print('n', n, 'M3 SAT', E, 'rc at E+1', r, flush=True)
