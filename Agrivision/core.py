"""Image tiling and class-aware duplicate suppression."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Detection:
    box: tuple
    score: float
    cls: int

def tiles(w,h,size=640,overlap=.2):
    if min(w,h,size)<=0 or not 0<=overlap<1: raise ValueError('Invalid dimensions or overlap')
    step=max(1,int(size*(1-overlap)))
    def starts(n):
        end=max(0,n-size)
        return sorted(set(range(0,end+1,step))|{end})
    return [(x,y,min(x+size,w),min(y+size,h)) for y in starts(h) for x in starts(w)]

def iou(a,b):
    inter=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    area=lambda c:max(0,c[2]-c[0])*max(0,c[3]-c[1])
    union=area(a)+area(b)-inter
    return inter/union if union else 0

def nms(detections,threshold=.5):
    kept=[]
    for d in sorted(detections,key=lambda d:d.score,reverse=True):
        if not any(d.cls==k.cls and iou(d.box,k.box)>threshold for k in kept): kept.append(d)
    return kept
