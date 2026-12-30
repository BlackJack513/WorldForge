"""Run in the saved scene, passing one or more names after --."""
import bpy,sys
from pathlib import Path
base=Path(bpy.data.filepath).parent
(base/'renders').mkdir(exist_ok=True)
s=bpy.context.scene
for key in sys.argv[sys.argv.index('--')+1:]:
    cam,w,h,samples,path = {
        'proof':('01',1200,736,4,'renders/proof.png'),
        'cloudproof':('06',1280,500,4,'renders/cloudproof.png'),
        'clouds':('06',1920,750,10,'renders/clouds.png'),
        'previous-clouds':('06',1920,750,8,'renders/previous-clouds.png'),
        'test':('04',960,580,4,'renders/test.png'),
        'trial':('07',1200,738,4,'renders/horse-proof.png'),
        'pair':('12',1480,620,6,'renders/飞马过关.png'),
        'testpair':('12',1040,436,3,'renders/pair-test.png'),
        'sample':('09',960,960,3,'renders/land-test.png'),
        'vista':('13',1560,800,7,'renders/关山行舟.png'),
        'cover':('50',2160,2160,7,'cover.png'),
        'skiff-proof':('54',960,480,3,'renders/归舟试样.png'),
        'frame-proof':('55',960,540,3,'renders/回纹试样.png'),
        'skiff':('54',1920,1080,6,'renders/江上归舟.png'),
        'frame':('55',1920,1080,6,'renders/回纹收角.png'),
        'opening-test':('50',930,930,3,'renders/开局试样.png'),
        'flat-test':('51',880,968,3,'renders/俯看试样.png'),
        'rank-test':('52',980,540,3,'renders/朱阵试样.png'),
        'black-test':('53',980,540,3,'renders/墨阵试样.png'),
        'opening-flat':('51',2160,2376,9,'renders/九路十横.png'),
        'red-line':('52',1800,992,8,'renders/朱阵.png'),
        'black-line':('53',1800,992,8,'renders/墨阵.png'),
        'infantry-cover':('40',1720,1024,6,'renders/百战不退.png'),
        'infantry-test':('40',1196,712,3,'renders/兵卒试样.png'),
        'helm-test':('41',960,482,3,'renders/飞缨试样.png'),
        'ford-test':('44',1000,586,3,'renders/浪涌试样.png'),
        'silk-test':('47',708,874,3,'renders/残旗试样.png'),
        'silk':('47',1040,1284,6,'renders/破风残旗.png'),
        'command-test':('48',900,434,3,'renders/掌旗试样.png'),
        'command':('48',1320,636,6,'renders/墨甲行军.png'),
        'shields-test':('45',904,436,3,'renders/盾阵试样.png'),
        'shields':('45',1470,682,6,'renders/金甲盾阵.png'),
        'helm':('41',1320,653,5,'renders/铁胄飞缨.png'),
        'ford':('44',1296,760,5,'renders/踏浪渡河.png'),
        'march':('42',1640,570,5,'renders/侧望行军.png'),
        'ranks':('43',2100,474,6,'renders/五兵列阵.png'),
        'ranks-test':('43',1360,310,3,'renders/列阵试样.png'),
        'guards-cover':('32',1720,1024,6,'renders/九宫禁卫.png'),
        'guard-test':('32',1200,714,3,'renders/禁卫试样.png'),
        'lion-test':('37',856,536,3,'renders/狮首试样.png'),
        'hall-test':('38',940,500,3,'renders/重檐试样.png'),
        'spear-test':('39',650,794,3,'renders/长戟试样.png'),
        'lion':('37',1380,864,7,'renders/镇门金狮.png'),
        'hall':('38',1376,732,6,'renders/重檐叠拱.png'),
        'spear':('39',936,1144,6,'renders/玄甲长戟.png'),
        'door-test':('35',880,544,3,'renders/宫门试样.png'),
        'guard-top':('33',1660,888,5,'renders/九宫俯瞰.png'),
        'guard-wall':('34',1584,600,5,'renders/宫门横览.png'),
        'vermilion':('35',1232,762,5,'renders/丹阙.png'),
        'onyx':('36',1232,762,5,'renders/玄关.png'),
        'landscape-cover':('24',1720,1024,7,'renders/江山如画.png'),
        'wheel-cover':('19',1680,1024,7,'renders/铁骑破阵.png'),
        'river-test':('25',1480,746,3,'renders/合景试样.png'),
        'land-test':('24',1240,722,3,'renders/山河试样.png'),
        'river':('25',1920,940,7,'renders/两岸合景.png'),
        'counsellor':('26',1120,1120,6,'renders/锦绣山河.png'),
        'elephant':('27',1120,1120,6,'renders/神象镇岳.png'),
        'peaks':('28',1350,550,5,'renders/云海千峰.png'),
        'ivory-test':('29',1024,494,3,'renders/金鞍试样.png'),
        'scroll-test':('30',1120,470,3,'renders/画卷试样.png'),
        'tide-test':('31',960,620,3,'renders/水口试样.png'),
        'ivory':('29',1560,752,7,'renders/白象金鞍.png'),
        'scroll':('30',1680,704,7,'renders/金碧山水.png'),
        'tide':('31',1440,930,7,'renders/一水相连.png'),
        'wheel-test':('19',1200,732,3,'renders/车试样.png'),
        'flag-test':('22',960,570,3,'renders/旗试样.png'),
        'blade-test':('23',960,620,3,'renders/戈试样.png'),
        'flag':('22',1440,855,9,'renders/烈旗.png'),
        'blade':('23',1440,930,9,'renders/霜戈.png'),
        'wheel':('20',1080,1080,6,'renders/朱车.png'),
        'armor':('21',1350,550,5,'renders/车甲.png'),
        'cannon-cover':('14',1680,1024,6,'renders/重炮镇关.png'),
        'horse-cover':('07',1920,1180,8,'renders/飞马双子.png'),
        'cannon-test':('14',1200,732,3,'renders/炮试样.png'),
        'casting-test':('17',1040,500,3,'renders/铜铸试样.png'),
        'casting':('17',1680,810,10,'renders/墨炮铜铸.png'),
        'gate-test':('18',624,624,4,'renders/关隘试样.png'),
        'gate':('18',1080,1080,8,'renders/穿关.png'),
        'cannon':('15',1080,1080,5,'renders/朱炮.png'),
        'thunder':('16',1350,550,5,'renders/方雷纹.png'),
        'red':('08',1120,1120,6,'renders/赤兔.png'),
        'black':('09',1120,1120,6,'renders/乌骓.png'),
        'wind':('10',1536,600,6,'renders/回风.png'),
        'four':('11',1056,1280,6,'renders/龙马.png'),
        'board':('02',960,1000,6,'renders/board.png'),
        'close':('03',1280,1280,8,'renders/close.png'),
        'detail':('04',1640,980,14,'renders/dragon.png'),
        'previous-general':('05',1280,1280,10,'renders/previous-general.png'),
        'general':('05',1280,1280,8,'renders/general.png')
    }[key]
    if key=='previous-clouds':
        import runpy
        runpy.run_path(str(Path(__file__).with_name('clouds.py')))['camera']()
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(cam))
    s.render.resolution_x,s.render.resolution_y=w,h
    s.cycles.samples=samples
    out=base
    if key.startswith('previous-'):
        assert base.name=='2026-12-30-twin-dragons'
        out=Path(__file__).resolve().parents[1]
    s.render.filepath=str(out/path)
    # Flag the reflection of the rim softbox off the dark lacquer
    # for the low waist exposure only. Restore the studio for other views.
    strip=next((o for o in s.objects if o.type=='LIGHT' and o.name.startswith('轮廓')),None)
    if key in ('peaks','guard-wall','vermilion','onyx','door-test') and strip:
        glossy=strip.visible_glossy
        strip.visible_glossy=False
    exposure=s.view_settings.exposure
    if key in ('lion-test','lion','guard-wall','vermilion','onyx','door-test'):
        s.view_settings.exposure+=.72 if key.startswith('lion') else .22
    moved=[]
    hidden=[]
    fill=None
    if key in ('march','shields-test','shields','command-test','command'):
        s.view_settings.exposure+=.24
    try:
        if key in ('ranks','ranks-test'):
            # Stage the five actual red pieces on a clear rank for this
            # shot only. Restore the saved display even on render failure.
            for o in s.objects:
                if o.get('infantry')=='兵':
                    moved.append((o,o.location.copy()))
                    o.location=((o['阵位']-3)*1.84,-3.68,0)
                elif o.parent and o.parent.get('纹样') and o.parent.get('infantry')!='兵' and not o.hide_render:
                    hidden.append(o)
                    o.hide_render=True
            from mathutils import Vector
            lamp=bpy.data.lights.new('军阵补光','AREA')
            lamp.shape='RECTANGLE'
            lamp.energy,lamp.size,lamp.size_y=138,8,.7
            fill=bpy.data.objects.new('军阵补光',lamp)
            s.collection.objects.link(fill)
            fill.location=(0,-7.6,1.3)
            fill.rotation_euler=(Vector((0,-3.68,.2))-fill.location).to_track_quat('-Z','Y').to_euler()
            bpy.context.view_layer.update()
        bpy.ops.render.render(write_still=True)
    finally:
        for o,loc in moved:o.location=loc
        for o in hidden:o.hide_render=False
        if fill:
            bpy.data.objects.remove(fill,do_unlink=True)
            bpy.data.lights.remove(lamp)
        if moved:bpy.context.view_layer.update()
        s.view_settings.exposure=exposure
        if key in ('peaks','guard-wall','vermilion','onyx','door-test') and strip:strip.visible_glossy=glossy
