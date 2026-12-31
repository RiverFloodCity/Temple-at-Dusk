from runpy import run_path
base=run_path('plans/rail.py')
rows=base['rows']
shots={r['id']:r for r in rows}
def change(k,**kw):shots['J%02d'%k].update(kw)
def add(num,offset=0,**kw):rows.insert(rows.index(shots['J%02d'%num])+offset,kw)
change(4,p=(-649,306,478),b=(-605,248,503),q=(0,0,607),d=(0,0,613),mm=26.4,sketch='R04b')
change(5,ev=.18)
change(14,p=(-9.66,-14.62,1.83),q=(-13.54,-8.31,2.14),b=(-8.12,-13.31,1.902),d=(-12.69,-8.31,2.14),mm=43,ap=4,focus=8.1,focus2=6.8,label='守像底座的铭文和两盏长明灯',scale='细部',move='横移',sketch='G06b')
rows.insert(11,rows.pop(13))
change(19,ev=.18)
change(33,label='日形地纹衬着悬空的金属环')
change(34,p=(-152,74,467),q=(-88,0,454),b=(-164,49,465),d=(-86,0,454),mm=47,ev=-.12)
change(39,p=(28.55,-4.07,.239),q=(27.39,-1.702,.221),b=(28.31,-3.58,.21),d=(27.25,-1.685,.21),mm=49,focus=2.03,focus2=1.48,ap=3.1)
change(43,p=(-1.79,.27,.88),q=(.3,-1.36,.64),mm=61,focus=2.12,focus2=2.35,ap=4.2)
change(44,p=(.19,-3.24,.72),b=(.02,-3.91,.755),q=(0,0,1.26))
for i in [45,46,50]:change(i,role='尺度')
add(47,id='J56',scene='S15',sec=4.5,chapter=rows[46]['chapter'],scale='构件',move='定机',role='尺度',live=True,sketch='L101',label='升降门分开，透过环窗看另一座塔',at=40,rate=.68,p=(0,-8.874,1.49),q=(0,-1.88,1.65),mm=21.72,ev=.14)
change(51,p=(5.48,-8.98,2.35),q=(2.65,.88,2.16),mm=18.2)
change(52,p=(-2,4.37,3.8),q=(-179,444,-265),d=(-177,444,-326),rate=.68,at=38)
change(53,at=74,rate=.525)
change(54,scene='S22',rate=1,mm=77,ev=.18,sketch='D06 horizon')
change(55,at=115.5,rate=.799,ev=.14)
updates='J04,J14,J34,J39,J43,J44,J45,J46,J50,J51,J52,J53,J54,J55,J56'
