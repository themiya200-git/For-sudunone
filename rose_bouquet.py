"""Red ASCII rose bouquet. Run it to see it in colour in a terminal."""
import math
W,H=44,36
grid=[[None]*W for _ in range(H)]
def put(x,y,ch,col):
    if 0<=x<W and 0<=y<H: grid[y][x]=(ch,col)
# wrapping paper and stems
for y in range(17,34):
    half=max(3,int(18-(y-17)*1.0))
    for x in range(22-half,22+half+1):
        put(x,y,'\\' if x<22 else '/', '#f3d9b1' if (x+y)%4 else '#d9b27c')
for y in range(29,36):
    for x in (19,21,23,25): put(x,y,'|','#3fa34d')
# leaves
for cx,cy in [(5,12),(38,12),(9,18),(34,18),(22,2)]:
    for dx in range(-4,5):
        for dy in range(-2,3):
            if abs(dx)/4+abs(dy)/2<=1: put(cx+dx,cy+dy,'&','#2e9e4f')
# roses: a spiral of petals, back row first
reds=['#ff1744','#e00030','#ff4d6d','#b80028']
for cx,cy in [(15,5),(29,5),(9,10),(22,9),(35,10),(15,15),(29,15),(22,18)]:
    for y in range(cy-4,cy+5):
        for x in range(cx-7,cx+8):
            dx,dy=(x-cx)/6.5,(y-cy)/3.6
            r=math.hypot(dx,dy)
            if r<=1:
                v=(r*3+math.atan2(dy,dx)/math.tau)%1
                put(x,y,'@' if r<.25 else ('(' if dx<0 else ')') if v<.3 else '%&#*'[int(v*4)%4],
                    reds[(int(r*3+v*2))%4])
# ribbon
for i,ch in enumerate('>>=(@)=<<'): put(18+i,25,ch,'#ff1744')
def ansi(c): return '\033[1;38;2;%d;%d;%dm'%tuple(int(c[i:i+2],16) for i in (1,3,5))
def html():
    return '\n'.join(''.join(' ' if not p else f'<span style="color:{p[1]}">{p[0]}</span>' for p in row) for row in grid)
if __name__=='__main__':
    for row in grid: print(''.join(' ' if not p else ansi(p[1])+p[0] for p in row)+'\033[0m')
