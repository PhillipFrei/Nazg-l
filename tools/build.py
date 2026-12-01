"""Generate temporary full-figure technical sprites and an installable XML prototype.
No external game DLLs are needed or redistributed. Pillow is the only dependency.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import xml.etree.ElementTree as ET
import zipfile, shutil
ROOT=Path(__file__).resolve().parents[1]
MOD=ROOT/'Nazgul'
OUT=MOD/'Textures'/'Nazgul'
OUT.mkdir(parents=True,exist_ok=True)
S=3
def sprite(direction):
    im=Image.new('RGBA',(384*S,384*S),(0,0,0,0))
    d=ImageDraw.Draw(im)
    def p(coords,fill,outline='#111418',width=2):
        pts=[(int(x*S),int(y*S)) for x,y in coords]
        d.polygon(pts,fill=fill)
        if outline: d.line(pts+[pts[0]],fill=outline,width=width*S,joint='curve')
    def l(coords,fill,width=2):
        d.line([(int(x*S),int(y*S)) for x,y in coords],fill=fill,width=width*S,joint='curve')
    side=direction=='east'
    back=direction=='north'
    # Tattered outer cape, separate folds, feet and armored silhouette.
    p([(152,93),(226,92),(252,137),(267,207),(296,340),(267,325),(255,354),(233,333),(218,356),(192,340),(169,356),(151,336),(129,349),(112,327),(85,343),(113,211),(128,139)],'#24282c')
    p([(143,115),(168,123),(152,213),(125,326),(115,312),(130,208)],'#363b40')
    p([(226,112),(247,142),(260,241),(280,328),(258,316),(239,234)],'#353a3e')
    p([(168,146),(211,146),(229,320),(212,345),(191,328),(173,344),(154,321)],'#161a1e')
    for a in [[(150,145),(146,215),(127,314)],[(163,167),(159,248),(151,321)],[(217,153),(227,240),(235,329)],[(239,156),(247,241),(265,319)],[(192,168),(184,242),(188,329)]]:
        l(a,'#50565a',2)
    if not back:
        p([(166,120),(214,120),(226,151),(213,192),(190,203),(168,191),(155,150)],'#41474b')
        for y in [145,157,169,181]: l([(166,y),(190,y+7),(215,y)],'#777b7b',2)
    else:
        p([(146,113),(231,113),(229,181),(213,252),(197,331),(182,262),(162,181)],'#30353a')
        for x in [166,181,198,214]: l([(x,135),(192+(x-192)*0.7,218),(x,312)],'#4b5155',2)
    for x,sgn in [(145,-1),(234,1)]:
        p([(x,112),(x+sgn*27,127),(x+sgn*21,151),(x+sgn*7,158),(x-sgn*12,140)],'#52585b')
        l([(x,116),(x+sgn*23,129),(x+sgn*13,145)],'#939794',2)
        p([(x+sgn*13,151),(x+sgn*23,181),(x+sgn*9,205),(x-sgn*5,190)],'#363d41')
        p([(x+sgn*9,193),(x+sgn*16,208),(x+sgn*3,220),(x-sgn*4,206)],'#656b6d')
    # Crown and helm. The east view has a forward-projecting faceplate.
    p([(159,65),(173,45),(209,45),(225,67),(223,104),(206,121),(176,117),(160,99)],'#41474b')
    if back:
        p([(168,61),(191,50),(214,61),(214,102),(192,114),(168,100)],'#34393d')
        l([(192,54),(192,108)],'#777d7c',2)
    elif side:
        p([(177,63),(215,61),(231,80),(219,87),(229,98),(210,112),(181,102)],'#606668')
        p([(203,76),(224,79),(214,85),(203,84)],'#080a0c',None)
        p([(207,91),(226,97),(213,106),(205,102)],'#080a0c',None)
    else:
        p([(171,69),(191,60),(211,69),(211,105),(192,115),(172,104)],'#080a0c')
        p([(161,69),(180,62),(189,78),(175,85),(165,80)],'#767c7c')
        p([(222,69),(204,62),(195,78),(209,85),(219,80)],'#767c7c')
        p([(192,59),(201,77),(192,88),(183,77)],'#656a6d')
    p([(160,69),(149,37),(170,53),(168,27),(183,48),(191,12),(200,48),(215,28),(213,54),(235,37),(224,69),(211,59),(192,61),(173,59)],'#747a7c')
    l([(149,37),(170,53),(168,27),(183,48),(191,12),(200,48),(215,28),(213,54),(235,37)],'#a5a9a7',2)
    # Integrated sword: no separate apparel/weapon graphic.
    if not back:
        if side: blade=[(247,196),(263,202),(312,311),(307,337),(293,322)]
        else: blade=[(119,205),(131,210),(99,331),(84,347),(85,326)]
        p(blade,'#919897');l([blade[0],blade[-1]],'#d2d5d2',2)
        if side: l([(235,205),(270,191)],'#838987',6)
        else: l([(108,203),(143,215)],'#838987',6)
    return im.resize((384,384),Image.Resampling.LANCZOS)
for direction in ('south','north','east'):
    sprite(direction).save(OUT/f'WitchKing_{direction}.png')
# Validate every XML and the graphics referenced by the PawnKindDef.
for f in MOD.rglob('*.xml'): ET.parse(f)
for direction in ('south','north','east'):
    with Image.open(OUT/f'WitchKing_{direction}.png') as im:
        assert im.size==(384,384) and im.mode=='RGBA'
        assert im.getpixel((0,0))[3]==0 and im.getchannel('A').getbbox()
dist=ROOT/'dist';dist.mkdir(exist_ok=True)
zip_path=dist/'Nazgul_v0.1.0-dev1_Komplettmod.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(MOD.rglob('*')):
        if f.is_file(): z.write(f,f.relative_to(ROOT))
with zipfile.ZipFile(zip_path) as z: assert z.testzip() is None
print(zip_path)
