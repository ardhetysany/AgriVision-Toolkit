import argparse,json,time
from collections import Counter
from pathlib import Path
from .core import Detection,tiles,nms

def main():
    p=argparse.ArgumentParser(description='Compare YOLO full-image and fixed-tile inference')
    p.add_argument('image'); p.add_argument('--weights',required=True); p.add_argument('--mode',choices=['full','fixed','both'],default='both'); p.add_argument('--size',type=int,default=640); p.add_argument('--overlap',type=float,default=.2); p.add_argument('--conf',type=float,default=.25); p.add_argument('--output',default='results')
    a=p.parse_args()
    import cv2
    from ultralytics import YOLO
    image=cv2.imread(a.image)
    if image is None: p.error('Cannot read image')
    h,w=image.shape[:2]; model=YOLO(a.weights); out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    # Warm-up is excluded from measured latency.
    model.predict(image,imgsz=a.size,verbose=False)
    for mode in (['full','fixed'] if a.mode=='both' else [a.mode]):
        start=time.perf_counter(); ds=[]
        regions=[(0,0,w,h)] if mode=='full' else tiles(w,h,a.size,a.overlap)
        for x,y,r,b in regions:
            result=model.predict(image[y:b,x:r],imgsz=a.size,conf=a.conf,verbose=False)[0]
            for box,score,cls in zip(result.boxes.xyxy.cpu().tolist(),result.boxes.conf.cpu().tolist(),result.boxes.cls.cpu().tolist()):
                ds.append(Detection((box[0]+x,box[1]+y,box[2]+x,box[3]+y),score,int(cls)))
        ds=nms(ds); elapsed=time.perf_counter()-start
        counts=Counter(str(model.names[d.cls]) for d in ds); canvas=image.copy()
        for d in ds:
            x,y,r,b=map(int,d.box); cv2.rectangle(canvas,(x,y),(r,b),(0,200,0),2); cv2.putText(canvas,f'{model.names[d.cls]} {d.score:.2f}',(x,max(15,y)),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,200,0),1)
        cv2.imwrite(str(out/f'{mode}.jpg'),canvas)
        report=dict(mode=mode,tiles=len(regions),seconds=elapsed,total=len(ds),counts=dict(counts),detections=[dict(box=d.box,score=d.score,cls=d.cls) for d in ds]); (out/f'{mode}.json').write_text(json.dumps(report,indent=2)); print(json.dumps({k:v for k,v in report.items() if k!='detections'}))
if __name__=='__main__': main()
