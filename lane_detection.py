import cv2
import numpy as np


def detect_lane(frame):
    h, w = frame.shape[:2]
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    roi = gray[int(h * 0.57):]

    if np.mean(roi < 90) > 0.25:
        cv2.putText(frame, "NO VALID LANE",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 2)
        return frame, None

    mask = cv2.threshold(gray, 90, 255, cv2.THRESH_BINARY_INV)[1]
    mask[:int(h * .57)] = 0
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, labels, stats, centers = cv2.connectedComponentsWithStats(mask)
    candidates = []
    for i in range(1, n):
        x, y, bw, bh, area = stats[i]
        cx, cy = centers[i]
        if x <= 2 or x + bw >= w - 2 or y <= int(h*.57)+2 or y+bh >= h-2:
            continue
        if not (20 <= area <= w*h*.012 and 4 <= bw <= w*.14 and 4 <= bh <= h*.15):
            continue
        if area/(bw*bh) < .32 or not (.2 <= bw/bh <= 4):
            continue
        # Require light road immediately beside the marking.
        pad = max(5, bw//2)
        left = gray[y:y+bh, max(0,x-pad):x]
        right = gray[y:y+bh, x+bw:min(w,x+bw+pad)]
        if not left.size or not right.size or min(np.median(left),np.median(right)) < 125:
            continue
        candidates.append((float(cx),float(cy)))
    best = []
    best_score = -1
    for a in candidates:
        for b in candidates:
            if b[1]-a[1] < h*.045:
                continue
            slope = (b[0]-a[0])/(b[1]-a[1])
            if abs(slope)>4:
                continue
            chain = [p for p in candidates if abs(p[0]-(a[0]+slope*(p[1]-a[1]))) < w*.055]
            if len(chain)<2:
                continue
            span = max(p[1] for p in chain)-min(p[1] for p in chain)
            score = len(chain)+span/h-abs(b[0]-w/2)/w*.25
            if score>best_score:
                best,best_score=chain,score
    if len(best)<2:
        return frame,None
    best.sort(key=lambda p:p[1])
    if best[-1][1] < h*.73:
        return frame,None
    # Aim at a visible dash near the lower-middle part of the image.
    target = min(best,key=lambda p:abs(p[1]-h*.82))
    cx,cy = map(int,target)
    error = cx-w//2
    for p in best:
        cv2.circle(frame,tuple(map(int,p)),6,(0,255,0),-1)
    cv2.line(frame,(w//2,h-1),(cx,cy),(0,255,0),3)
    cv2.line(frame,(w//2,int(h*.7)),(w//2,h-1),(255,0,0),2)
    cv2.putText(frame,f'Lane Error: {error}',(20,40),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
    return frame,error
