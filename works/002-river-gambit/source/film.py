"""Invoke the offscreen GL renderer through npm run film -- 002."""
from pathlib import Path
import os,subprocess,shutil
source=Path(__file__).resolve().parent
base=source.parents[2]
py=os.environ.get('WORLDFORGE_PYTHON') or shutil.which('python')
env=os.environ.copy()
env['PYTHONPATH']=os.pathsep.join([str(base/'.tools/orbit'),str(base/'.tools/film'),os.environ.get('PYTHONPATH','')])
for key in ('PYTHONHOME','__PYVENV_LAUNCHER__'):
    env.pop(key,None)
if not py:raise RuntimeError('Set WORLDFORGE_PYTHON to your Python 3.12 executable.')
subprocess.run([py,'-u',str(source/'orbit.py'),'--movie'],env=env,check=True)

