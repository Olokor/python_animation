"""python make_all.py        makes all six shorts, one after the other. Safe to stop and run again.
   python make_all.py 1 3 5  only those"""
import sys, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
for n in (sys.argv[1:] or '1 2 3 4 5 6'.split()):
    print('==== short', n, flush=True)
    if subprocess.run([sys.executable, os.path.join(here, 'short%s.py' % n), 'all']).returncode: sys.exit('short %s stopped. Read the error above, then run the same command again.' % n)
