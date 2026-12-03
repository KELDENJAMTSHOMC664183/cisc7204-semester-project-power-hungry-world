"""Execute the read-only review notebook using the running Python environment."""
from pathlib import Path
import json,os,sys,asyncio
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'Review_Run';OUT.mkdir(exist_ok=True)
for name in ['ipython','config','runtime']:(OUT/name).mkdir(exist_ok=True)
os.environ['IPYTHONDIR']=str(OUT/'ipython')
os.environ['JUPYTER_CONFIG_DIR']=str(OUT/'config')
if sys.platform=='win32':asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
import nbformat
from nbclient import NotebookClient
kernel_dir=OUT/'kernels/team03_review';kernel_dir.mkdir(parents=True,exist_ok=True)
(kernel_dir/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Team 03 review Python','language':'python'}),encoding='utf8')
os.environ['JUPYTER_PATH']=str(OUT)+os.pathsep+os.environ.get('JUPYTER_PATH','')
os.environ['JUPYTER_RUNTIME_DIR']=str(OUT/'runtime')
nb=nbformat.read(ROOT/'Notebooks/Project_Results_and_Visual_Storytelling.ipynb',as_version=4)
nbformat.validate(nb)
NotebookClient(nb,timeout=180,kernel_name='team03_review',resources={'metadata':{'path':str(ROOT)}}).execute()
target=OUT/'Project_Results_and_Visual_Storytelling.executed.ipynb';nbformat.write(nb,target)
print('PASS: read-only review notebook executed:',target)
