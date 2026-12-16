import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/generation/build_v1.sh')
t=p.read_text(encoding='utf-8')
t=t.replace('$GEN/regen/shorts08_cut4_regen.mp4','$GEN/regen/shorts08_cutcut4_regen.mp4')
for n in [5,6,7,8]:
    t=t.replace('$GEN/regen2/shorts08_cut%d_r2.mp4'%n,'$GEN/regen2/shorts08_cutcut%d_r2.mp4'%n)
t=t.replace('$GEN/regen2/shorts08_cut1_r3.mp4','$GEN/regen2/shorts08_cut1_r3.mp4')
p.write_text(t,encoding='utf-8')
print('fixed')
