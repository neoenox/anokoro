import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/generation/regen2/cut1_r3.txt')
t='A cinematic photorealistic vertical 9:16 video. ONLY the evening sky above a Japanese town in 1985, with dark tree branch silhouettes and a single warm street lamp glowing at the bottom of the frame. No ground, no wall, no buildings, no storefronts, no signs, no post box, no people, no text, no logos, no readable characters of any kind anywhere in the frame. Static camera. Calm warm dusk light. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.'
p.write_text(t,encoding='utf-8')
print('written',len(t))
