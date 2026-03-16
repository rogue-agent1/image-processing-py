"""Image Processing — convolution, blur, edge detection, threshold."""
import math
def create_image(w,h,fill=0): return [[fill]*w for _ in range(h)]
def convolve(img,kernel):
    h,w=len(img),len(img[0]); kh,kw=len(kernel),len(kernel[0])
    oh,ow=h-kh+1,w-kw+1
    out=create_image(ow,oh)
    for i in range(oh):
        for j in range(ow):
            out[i][j]=sum(img[i+ki][j+kj]*kernel[ki][kj] for ki in range(kh) for kj in range(kw))
    return out
def gaussian_blur(img,size=3):
    k=[[1,2,1],[2,4,2],[1,2,1]]; d=16
    out=convolve(img,k)
    return [[v/d for v in row] for row in out]
def sobel(img):
    gx=[[-1,0,1],[-2,0,2],[-1,0,1]]; gy=[[-1,-2,-1],[0,0,0],[1,2,1]]
    dx=convolve(img,gx); dy=convolve(img,gy)
    h,w=len(dx),len(dx[0])
    return [[math.sqrt(dx[i][j]**2+dy[i][j]**2) for j in range(w)] for i in range(h)]
def threshold(img,t):
    return [[255 if v>t else 0 for v in row] for row in img]
def histogram(img):
    hist=[0]*256
    for row in img:
        for v in row: hist[min(255,max(0,int(v)))]+=1
    return hist
if __name__=="__main__":
    img=create_image(10,10,128)
    for i in range(10):
        for j in range(5,10): img[i][j]=255
    edges=sobel(img)
    edge_max=max(max(row) for row in edges)
    assert edge_max>0, f"Edge max was {edge_max}"
    blurred=gaussian_blur(img)
    assert len(blurred)==8 and len(blurred[0])==8
    binary=threshold(img,200)
    assert binary[0][0]==0 and binary[0][9]==255
    print(f"Edges max: {edge_max:.1f}, blur: {len(blurred)}x{len(blurred[0])}")
    print("All tests passed!")
