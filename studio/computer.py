# Render the original ZV desk computer; Blender 4.2, Cycles CPU
import bpy as B, math, sys, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as project
from math import pi,cos,sin
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
s.render.engine='CYCLES'; s.cycles.samples=int(os.getenv('SAMPLES','5'));s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.render.resolution_x= int(os.getenv('RES','860'));s.render.resolution_y=int(s.render.resolution_x*.88);s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=B.data.worlds.new('studio');s.world.color=(.14,.12,.11)
def mat(name,col,rough=.46,metal=0.,glow=0.):
 m=B.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if glow: p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=glow
 return m
cream=mat('Bone',(.67,.611,.492));light=mat('Ice',(.85,.8,.68));gray=mat('Putty',(.315,.28,.23));brown=mat('Bakelite',(.09,.068,.048));black=mat('Gap',(.008,.006,.005));key=mat('Key',(.16,.14,.117));glass=mat('Black glass',(.002,.003,.004),.155,.22);red=mat('Vermilion',(1,.065,.002),.37);led=mat('Lit', (1,.078,.002),.3,0,4);chrome=mat('steel',(.34,.30,.28),.26,.95)
def finish(ob,m,b=0.):
 ob.data.materials.append(m)
 if b:
  mod=ob.modifiers.new('soft edges','BEVEL'); mod.width=b;mod.segments=6 if b>.06 else 3;mod.harden_normals=True
  mod=ob.modifiers.new('smooth highlights','WEIGHTED_NORMAL');mod.keep_sharp=True
 return ob
def box(x,y,z,w,d,h,m,b=.01):
 B.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=B.context.object;o.dimensions=(w,d,h);B.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(o,m,b)
def drum(x,y,z,r,d,m,ax=0):
 B.ops.mesh.primitive_cylinder_add(vertices=48, radius=r,depth=d,location=(x,y,z),rotation=(pi/2 if ax==0 else 0,pi/2 if ax==1 else 0,0));return finish(B.context.object,m,min(.009,d*.25))
def wire(points,m,rad=.03):
 cu=B.data.curves.new('cord','CURVE');cu.dimensions='3D';cu.resolution_u=16;cu.bevel_depth=rad;cu.bevel_resolution=3;sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(points)-1)
 for p,co in zip(sp.bezier_points,points):p.co=co;p.handle_left_type=p.handle_right_type='AUTO'
 o=B.data.objects.new('cable',cu);s.collection.objects.link(o);finish(o,m)
def label(text,x,y,z,size,m,face=True):
 cu=B.data.curves.new('ink','FONT');cu.body=text;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size;cu.space_character=1.1;ob=B.data.objects.new('print',cu);s.collection.objects.link(ob);ob.location=(x,y,z);ob.rotation_euler[0]=pi/2 if face else 0;finish(ob,m)
# body with recessed seams and slotted rear shell
box(0,.2,.14,3.40,2.57,.24,brown,.082);box(0,.16,.265,3.64,2.79,.23,gray,.086)
box(0,.39,2.20,3.78,2.34,3.82,cream,.17);box(0,-.8,2.2,3.76,.14,3.77,brown,.05);box(0,-1.085,2.2,3.84,.555,3.86,cream,.14)
for i in range(21):
 y=-.423+i*.079
 box(1.890,y,3.52,.011,.039,.65,brown,.005);box(1.896,y,3.533,.006,.03,.61,black,.002)
 box(1.39,y,4.111,.637,.041,.007,brown,.003)
 box(1.89,y,.75,.012,.041,.45,brown,.005)
for y in [-.52,1.23]:
 for z in (1.17,2.98):drum(1.89,y,z,.05,.005,gray,1);drum(1.895,y,z,.027,.006,brown,1)
box(1.892,.77,1.39,.012,.83,.29,gray,.005)
for i in range(25):box(1.903,.44+.026*i,1.395,.009,.007 if i%3 else .02,.151,brown,.001)
# rounded concentric curved CRT bezel
zc=2.536
def loop(w,h,y,rank):
 pts=[]
 for i in range(192):
  t=i*pi/96; a=cos(t);b=sin(t);pts.append((math.copysign(abs(a)**(2/rank),a)*w/2,y,zc+math.copysign(abs(b)**(2/rank),b)*h/2))
 return pts
def ring(a,b,m):
 mesh=B.data.meshes.new('lip');mesh.from_pydata(a+b,[],[(i,(i+1)%192,192+(i+1)%192,192+i) for i in range(192)]);mesh.update();o=B.data.objects.new('CRT',mesh);s.collection.objects.link(o);finish(o,m)
 for f in mesh.polygons:f.use_smooth=True
prev=loop(3.57,2.85,-1.355,12)
for w,h,y,n,m in [(3.51,2.80,-1.445,12,cream),(3.44,2.73,-1.46,11,cream),(3.39,2.68,-1.46,11,light),(3.11,2.39,-1.39,7,gray),(3.04,2.34,-1.408,7,brown),(3,2.3,-1.418,6,black)]:
 cur=loop(w,h,y,n);ring(prev,cur,m);prev=cur
for i in range(1,24):
 f=1-i/24;cur=loop(3*f,2.30*f,-1.418-.104*(1-f*f),6);ring(prev,cur,glass);prev=cur
ring(prev,loop(.001,.001,-1.522,6),glass)
# recessed loudspeaker, drive and switches
for i in range(8):
 x=-1.52+.072*i;box(x,-1.369,.748,.038,.019,.45,gray,.009);box(x,-1.381,.751,.027,.01,.422,black,.004)
box(.827,-1.373,.805,1.706,.036,.135,gray,.016);box(.827,-1.395,.814,1.62,.02,.082,black,.009)
box(1.4,-1.38,.558,.34,.044,.106,brown,.018);box(1.4,-1.416,.559,.296,.072,.082,red,.016)
box(.067,-1.38,.56,.115,.017,.051,led,.005);label('ZV   /   01',.56,-1.378,.56,.092,brown)
for x in (-.64,-.31):
 drum(x,-1.378,.751,.139,.043,brown);drum(x,-1.437,.751,.117,.126,gray);drum(x,-1.504,.751,.1,.01,light);box(x,-1.512,.81,.012,.008,.05,key,.003)
# rich front badge
box(-1.31,-1.371,1.034,.53,.025,.115,red,.009);label('Z V',-1.31,-1.388,1.034,.102,light)
# coiled leads
wire([(1.34,.85,.2),(2.25,1.13,.08),(2.84,.65,.075),(2.61,-.03,.074),(2.18,-.82,.073),(2.56,-1.52,.076),(2.60,-2.16,.08),(2.26,-2.66,.12)],gray,.036)
wire([(-1.75,.67,.21),(-2.58,.25,.12),(-2.52,-.62,.08),(-2.12,-1.35,.07),(-2.1,-1.85,.08),(-1.47,-2.13,.18)],gray,.04)
# chunky keyboard and two-tone keys
cx=-.135;cy=-2.734
box(cx,cy,.085,3.837,1.376,.15,brown,.065);box(cx,cy,.163,3.905,1.445,.215,cream,.072);box(cx,cy,.27,3.693,1.219,.036,key,.018)
rows=['ESC 1 2 3 4 5 6 7 8 9 0 - + DEL','TAB Q W E R T Y U I O P [ ]','CAP A S D F G H J K L : ENTER','SHIFT Z X C V B N M , . / UP','CTRL ALT SPACE ALT < v >']
for row,line in enumerate(rows):
 keys=line.split(); units=[{'TAB':1.5,'SHIFT':2,'ENTER':2,'CAP':1.75,'ALT':1.5,'CTRL':1.5,'SPACE':6.25}.get(k,1) for k in keys];units[-1]+=15-sum(units);x=cx-1.793
 for j,(k,u) in enumerate(zip(keys,units)):
  w=u*3.586/15;xx=x+w/2;yy=cy+.458-.229*row;x+=w
  m=red if k in ('ESC','ENTER') else key if len(k)>1 and k!='SPACE' or k in '<v>' else light
  box(xx,yy,.333,w-.018,.21,.13,m,.027)
  if k!='SPACE': label(k,xx,yy+.015,.4,.048 if len(k)>1 else .066,light if m in (red,key) else brown,False)
box(2.27,-2.891,.124,.473,.823,.22,cream,.1);box(2.27,-2.704,.214,.39,.323,.071,gray,.03);box(2.27,-2.707,.25,.01,.275,.007,brown,.003)
# soft key light, warm edge, neutral bounce

def point(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
def area(pos,power,size,color):
 B.ops.object.light_add(type='AREA',location=pos);o=B.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color;point(o,(0,0,2))
area((-4.1,-4.8,8),1050,4,(1,.915,.77));area((4,3.4,5.4),660,2.6,(1,.18,.045));area((3.85,-5,2.8),65,5,(.76,.83,1))
B.ops.object.camera_add(location=(6.25,-14.1,6.95));cam=B.context.object;point(cam,(0,-.65,2.06));cam.data.type='ORTHO';cam.data.ortho_scale=7.28;s.camera=cam
B.context.view_layer.update()
def proj(pt):
 p=project(s,cam,Vector(pt));return [round(p.x,6),round(1-p.y,6)]
print('SCREEN', [proj((x,-1.522,zc+z)) for x,z in [(-1.5,1.15),(1.5,1.15),(-1.5,-1.15)]])
s.render.filepath=os.path.abspath('computer.png');B.ops.render.render(write_still=True)
