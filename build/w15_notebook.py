# notebooks/w15_final_gd_3d.ipynb 만들기 (셀 내용은 w15_cells.py)
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
G = {}
exec(open(os.path.join(HERE, 'w15_cells.py'), encoding='utf-8').read(), G)
def src(t): return [l + '\n' for l in t.split('\n')[:-1]] + [t.split('\n')[-1]]
cells = [({'cell_type': 'markdown', 'metadata': {}, 'source': src(c)} if t == 'md' else {'cell_type': 'code', 'metadata': {}, 'execution_count': None, 'outputs': [], 'source': src(c)}) for t, c in G['CELLS']]
nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python', 'version': '3.10'}, 'colab': {}}, 'nbformat': 4, 'nbformat_minor': 5}
json.dump(nb, open(os.path.join(HERE, '..', 'notebooks', 'w15_final_gd_3d.ipynb'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(cells), 'cells')
