import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button
#rotate in 3d then interpolate to 2d


def rotate_y(points, xtheta,ytheta,ztheta):
    
    R_y = np.array([
        [ np.cos(ytheta), 0, np.sin(ytheta)],
        [ 0,            1, 0            ],
        [-np.sin(ytheta), 0, np.cos(ytheta)]
    ])
    
    R_x = np.array([
        [1,           0,            0],
        [0,np.cos(xtheta),-np.sin(xtheta)],
        [0,np.sin(xtheta),np.cos(xtheta)]
    ])
    R_z = np.array([
        [np.cos(ztheta),-np.sin(ztheta),0],
        [np.sin(ztheta),np.cos(ztheta),0],
        [0,0,1]])
    
    Rotated_y = points @ R_y.T
    Rotated_x = Rotated_y @ R_x.T
    return Rotated_x @ R_z.T

fig, ax = plt.subplots()
ax.set_xlim(-400, 400)
ax.set_ylim(-400, 400)
ax.set_aspect('equal')

points = np.array([
    [-100,-100,-100],
    [-100, 100,-100],
    [ 100, 100,-100],
    [ 100,-100,-100],
    [-100,-100,100],
    [-100, 100,100],
    [ 100, 100,100],
    [ 100,-100,100]
])
p1 = ax.plot([],[],'o')
p2 = ax.plot([],[],'o')
p3 = ax.plot([],[],'o')
p4 = ax.plot([],[],'o')
p5 = ax.plot([],[],'o')
p6 = ax.plot([],[],'o')
p7 = ax.plot([],[],'o')
p8 = ax.plot([],[],'o')


scat = ax.scatter([], [], s=50, cmap='viridis')

def project(points, distance=1600):
    projected = []
    for x, y, z in points:
        factor = distance / (distance + z)
        projected.append([x * factor, y * factor])
    return np.array(projected)


edges = [
    (0,1), (1,2), (2,3), (3,0),   # bottom square
    (4,5), (5,6), (6,7), (7,4),   # top square
    (0,4), (1,5), (2,6), (3,7)    # vertical edges
]

lines = []
for _ in edges:
    line, = ax.plot([], [], lw=2)
    lines.append(line)
xrotate = False
yrotate = False
zrotate = False

def updatextheta(event):
    global xrotate
    xrotate = not xrotate
def updateytheta(event):
    global yrotate
    yrotate = not yrotate
def updateztheta(event):
    global zrotate
    zrotate = not zrotate




axXbutton = plt.axes([0.75, 0.05, 0.08, 0.075])
axYbutton = plt.axes([0.84, 0.05, 0.08, 0.075])
axZbutton = plt.axes([0.93, 0.05, 0.08, 0.075])
bx = Button(axXbutton, 'X')
by = Button(axYbutton, 'Y')
bz = Button(axZbutton, 'Z')
bx.on_clicked(updatextheta)
by.on_clicked(updateytheta)
bz.on_clicked(updateztheta)

xtheta = 0
ytheta = 0
ztheta = 0
def animate(i):
    global xtheta,ytheta,ztheta
    if(xrotate):
        xtheta += (np.pi/180)

    if(yrotate):
        ytheta += (np.pi/180)

    if(zrotate):
        ztheta += np.pi/180
 

    rotated = rotate_y(points, xtheta,ytheta, ztheta)
    projected = project(rotated)

    x = projected[:,0]
    y = projected[:,1]
    z = rotated[:,2]

   
    # draw vertices
    scat.set_offsets(np.c_[x,y])
    scat.set_array(z)

    zmin, zmax = z.min(), z.max()

    for line, (i, j) in zip(lines, edges):
        line.set_data([x[i], x[j]], [y[i], y[j]])
        z_avg = (z[i] + z[j]) / 2
        line.set_color(plt.cm.viridis((z_avg - zmin) / (zmax - zmin)))

    return [scat, *lines]

ani = FuncAnimation(fig,animate, frames=180,interval=20)
plt.show()