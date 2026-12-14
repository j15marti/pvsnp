import itertools as it, random, networkx as nx
from fractions import Fraction
rng=random.Random(2374)
ng=ns=nr=adm=0
for n in range(3,7):
 for edges in it.combinations(list(it.combinations(range(n),2)), min(n+1,n*(n-1)//2)):
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(edges)
  if not nx.is_connected(G): continue
  h=min(Fraction(nx.cut_size(G,s),len(s)) for i in range(1,n//2+1) for s in it.combinations(range(n),i));d=max(dict(G.degree()).values());ng+=1
  if n>4 and rng.random()>.08:continue
  for _ in range(8):
   pins={i:rng.randrange(2) for i in rng.sample(range(len(edges)),rng.randrange(len(edges)+1))};R=G.copy();R.remove_edges_from(edges[i] for i in pins)
   J=max([1]+[len(s) for s in nx.biconnected_components(R)])
   assert 2*len(pins)+(h+d)*J>=h*n;ns+=1
   sol=[a for a in it.product(range(2),repeat=len(edges)) if all(a[i]==b for i,b in pins.items()) and all(sum(a[i] for i,e in enumerate(edges) if v in e)%2==0 for v in range(n))]
   if not sol:continue
   live=[i for i in range(len(edges)) if i not in pins]; idx={v:[i for i in live if v in edges[i]] for v in range(n)}
   # Each residual clause identified by actual vertex and forbidden local pattern.
   clauses=[(v,bits) for v in range(n) for bits in it.product(range(2),repeat=len(idx[v])) if (sum(bits)+sum(b for i,b in pins.items() if v in edges[i]))%2]
   cyclic=set(R.edges())-set(nx.bridges(R));cyclic|={e[::-1] for e in cyclic}
   for _ in range(4):
    owner={c:rng.randrange(3) for c in clauses};bad={i:[set(),set()] for i in live}
    for a in sol:
     for i in live:
      for v in edges[i]:
       bits=tuple((1-a[j]) if i==j else a[j] for j in idx[v]);bad[i][1-a[i]].add(owner[(v,bits)])
    # This is a necessary test for full U2271; use global solutions only.
    ok=all(not any(x!=y for x in z[0] for y in z[1]) for z in bad.values());nr+=1
    if not ok:continue
    adm+=1
    for block in nx.biconnected_component_edges(R):
     if len(block)<3:continue
     owners=set()
     for e in block:
      i=edges.index(tuple(sorted(e)));assert e in cyclic
      assert len(bad[i][0])==len(bad[i][1])==1 and bad[i][0]==bad[i][1]
      owners|=bad[i][0]
     assert len(owners)==1
print(dict(connected_graphs=ng,separator_checks=ns,partitions=nr,necessary_test_passes=adm))
