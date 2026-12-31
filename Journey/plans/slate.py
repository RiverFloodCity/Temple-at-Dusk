from runpy import run_path
arc=run_path('plans/arc.py')
rows=arc['rows']
change=arc['change']
change(3,v=2,ev=-.152)
change(4,p=(-647,315,478),b=(-609,300,499),mm=25.45,sketch='C01-C02')
change(8,p=(1.34,-2.615,.437),b=(1.63,-2.294,.331),q=(2.11,-1.55,.013),d=(2.277,-1.512,.013),mm=43,focus=1.39,focus2=1.124,ap=4.4,sketch='A03-A07',ev=-.24,label='着陆区嵌灯、航标与排水槽',move='低移')
change(23,live=False,role='空景')
change(25,p=(21.7,86.79,1.53),b=(22.05,88.214,1.53),ev=.205)
change(26,p=(-4.366,-23.864,1.64),q=(-5.19,-23.23,1.49),b=(-4.32,-23.988,1.64),d=(-5.19,-23.371,1.49),mm=52,focus=.892,focus2=.991,ap=3.2,ev=.29,label='藏卷匣的铜框索引和指示灯',sketch='B03')
change(33,label='穹顶下，星环映在地面放射纹上')
change(36,role='功能')
change(45,live=False,role='空景')
change(49,role='功能')
change(52,at=28,rate=.502)
change(53,at=75.25,rate=.494)
change(54,label='塔冠之外，整座圣殿与夜间的城市')
for r in rows:r['design']=2 if r['scene'] in ['S07','S08','S24'] else 1


# Exposure decisions taken from the negative tests. No change of camera.
for r in rows:
 k=r['scene']
 if k in ('S03','S02','S05','S24','NorthLight'):r['finish']=1
 if k in ('S10','S13','S25'):r['finish']=2
 if k in ('S17','S15','S20'):r['finish']=3
 if k in ('S23','S21'):r['finish']=5
 if k=='S01':r['finish']=2
 if r['id']=='J05':r['finish']=5
 if r['id']=='J31':r['finish']=0
 if r['id']=='J55':r['finish']=0


# Screen captions
change(1,label='从科洛桑天际线望向塔冠')
change(2,label='高架桥后露出圣殿的基座')
change(23,label='侧廊里明暗交替的柱列')
change(37,label='训练厅顶灯里的放射状叶纹')
change(48,label='十二席与嵌在地坪里的星盘')
change(49,label='议事厅环窗外的塔尖与城市灯火')
