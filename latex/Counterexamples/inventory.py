"""Rebuild the manuscript screen from a pinned Git tree. Uses Python 3.10+."""
import csv
import re
from pathlib import Path
from subprocess import check_output

BASE = "75b43eaa9b69987dedbb81007f73ec5eb971fe87"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROUTES = [
    (r'HC\d+|sampled_cut|address|exclusion|indexed_exact|shared_messages|acquisition|/decision/',"Hierarchy and shared observations"),
    (r'/F\d+|/CL\d+|rank|selectable|restriction|slope|dimension|monotone|rectangle|capacity',"Circuit restrictions and rank"),
    (r'cas1|conditional_|horn|invariant|anchor|support|signed|evidence|history|proof_carry|time_index|checkpoint|reconstruct|/cauc|adaptive_',"Certificates and histories"),
    (r'TR\d+|flow|frontier|fiber|witness|proof_spine|core|repair|pruning|3dm',"Witnesses and repair"),
    (r'maze|p_equals|constructive|stabili|guarded|cycle',"Constructive and constrained models"),
    (r'clock|williams|levin|squeeze|forbidden|moves|chain_rule|_fwld|stream|register|burst',"Resource tradeoffs and clocks"),
]
def git(*args):
    return check_output(['git', *args],cwd=ROOT).decode(errors='replace')

def label(path):
    return next((title for regex,title in ROUTES if re.search(regex,path,re.I)), "Additional manuscripts and component files")

def main():
    with (HERE/"inventory.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["path","source_blob","route_by_path","lines","conditional_terms","excerpt_start_line","source_excerpt","link"])
        count=0
        for s in git('ls-tree','-r',BASE).splitlines():
            desc,path=s.split('\t',1)
            if not path.endswith('.tex'):
                continue
            sha=desc.split()[-1]
            data=git('cat-file','blob',sha)
            lines=data.splitlines()
            matches=[i for i,l in enumerate(lines) if re.search(r'\b(conditional|unproved|hypothesi[sz]|hypothesis|conjectur\w*|remains open|open premise|unresolved|suffices to prove)\b',l,re.I) and not l.strip().startswith("%")]
            start=next((i for i in matches if len(lines[i])>60 and not lines[i].lstrip().startswith(("\\title","\\section","\\newcommand"))),matches[0] if matches else 0)
            excerpt=" ".join(" ".join(lines[start:start+5]).split())[:330]
            if excerpt and excerpt[0] in '=+-@':
                excerpt="'"+excerpt
            w.writerow([path,sha,label(path),len(lines),len(matches),start+1,excerpt,'https://github.com/j15marti/pvsnp/blob/'+BASE+'/'+path])
            count+=1
    print("Indexed",count,"TeX sources at",BASE)
if __name__ == "__main__":
    main()
