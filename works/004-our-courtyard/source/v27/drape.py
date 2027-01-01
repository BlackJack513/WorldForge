"""Measure the complete lower edge through the baked skinning transforms.
Corrections are translations of the six cloth guides. Keep the shoe tracks intact."""
import numpy as np
def edge_data(v,names):
    hem=[i for i,k in enumerate(names) if k.startswith("hem")]
    ids=v[:,10:15].astype(int);w=v[:,15:]
    mask=((np.isin(ids,hem)*w).sum(1)>.999)
    xyz=np.column_stack((v[mask,:3],np.ones(mask.sum(),np.float32)))
    ids,w=ids[mask],w[mask]
    ver=np.concatenate([xyz*(w*(ids==i)).sum(1)[:,None] for i in hem],axis=1)
    return hem,ver
def samples(v,names,b):
    hem,edge=edge_data(v,names)
    tr=b[:,hem,2,:].reshape(len(b),-1)
    out=[]
    for i in range(0,len(edge),4096):
        heights=np.einsum("ij,kj->ki",edge[i:i+4096],tr)
        out.append(np.min(heights,axis=1))
    return np.min(out,axis=0)
def smooth_guide(a):
    offset=np.zeros(len(a))
    for s,e in [(0,450),(450,600)]:
        h=a[s:e]
        # Anticipate the next step, so no part of the edge passes through the floor.
        up=np.maximum(0,.005-h)
        for dt in range(1,10):
            cost=.0018*dt**2
            up[dt:]=np.maximum(up[dt:],.005-h[:-dt]-cost)
            up[:-dt]=np.maximum(up[:-dt],.005-h[dt:]-cost)
        offset[s:e]=np.convolve(np.pad(up,2,mode="edge"),[.08,.19,.46,.19,.08],"valid")
    return offset
if __name__=='__main__':
    import sys
    for n in (sys.argv[1:] or ['../v26/mesh.npz','mesh.npz']):
        data=np.load(n);print(n)
        z=samples(data['v'],list(data['keys']),data['bones'])
        for s,e in [(0,66),(66,127),(127,226),(226,350),(350,450),(450,600)]:
            a=z[s:e]
            print(s,e,'low, median, high (mm)',np.round([min(a)*1000,np.median(a)*1000,max(a)*1000],2),'low at',s+a.argmin()+1)
        print('correction peak',max(smooth_guide(z)))

