"""Walking clock shared between the camera, stage audio and listening room.
Picture numbers are one-based. The audio has exactly 2000 samples per frame.
"""
STATIONS=[
 (1,'气闸','舱底的泵还在转。两声短促的金属响过后，外面的风才进来。','lock'),
 (78,'舷梯','踏板轻轻回弹。穿梭机正在散热，留意身后断续的轻响。','bay'),
 (209,'北坪','停机坪下方还有航道。先听飞行器从哪边靠近，再找它离开的方向。','bay'),
 (534,'引桥','护栏接头兜住了风。越往前，航道声就越低。','step'),
 (1284,'主阶','石阶把低处的车声挡在身后。门框两边的风道开始作响。','gate'),
 (1747,'铜门','穿过门槛时，留意门闩落下后的那一点回声。','gate'),
 (1958,'高厅','两排柱子之间悬着长幡。上方的布幅比远处的门闩更轻。','aisle'),
 (2347,'转向西廊','日轮移向左边。经过侧门时，声音从右边贴到身旁。','west'),
 (2582,'西廊','这里的墙离耳朵近了。走过几扇回风格栅，尽头是档案馆的门禁。','west'),
 (2988,'藏卷厅','查询台的风扇很低。听过几声短促的索引脉冲，再看书架的尽头。','record'),
 (3324,'星象仪','外壳轻轻震响，轴承在里面转动。沿着光圈抬头，听它最后归于安静。','index')]
# Choose shutter instants to follow the actual turn rather than a fixed interval.
CONTACTS=(1,48,78,137,209,282,357,441,534,620,710,818,930,1055,1178,
          1284,1381,1483,1588,1689,1747,1829,1958,2024,2121,2248,2347,
          2434,2500,2582,2699,2800,2881,2950,2988,3073,3162,3249,3324,3410,3495,3593,3671)
CHAPTERS=[(f,n) for f,n,_,_ in STATIONS]
RAIL='North light • rising to the vault'
SHIFT='North light • surveyed rise'
FRAME_COUNT=3696

