import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/generation/build_v1.sh')
t=p.read_text(encoding='utf-8')
# update regen2 paths: cut1 uses r3, cut5-8 use r2
t=t.replace('$GEN/regen/shorts08_cut1_regen.mp4','$GEN/regen2/shorts08_cut1_r3.mp4')
for n in [5,6,7,8]:
    t=t.replace('$GEN/regen/shorts08_cut%d_regen.mp4'%n,'$GEN/regen2/shorts08_cut%d_r2.mp4'%n)
# cut4 uses regen (from previous round, passed QC)
p.write_text(t,encoding='utf-8')
print('updated build_v1.sh')
