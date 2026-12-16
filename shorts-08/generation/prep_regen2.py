import json, pathlib, re
base=pathlib.Path('E:/syowa/anokoro/shorts-08/generation')
d=json.load(open(base/'prompts.json',encoding='utf-8'))
regen=base/'regen2'; regen.mkdir(exist_ok=True)
# Completely avoid commercial objects & signs: show only plain walls/sky/street, no storefronts, no cards, no registers
newtexts={
1:'A cinematic photorealistic vertical 9:16 video of a quiet Japanese shopping street at late afternoon in 1985. The camera faces only the paved sidewalk, a plain blank wall, and a single old street lamp. A small red post box stands far in the background with its front turned away from the camera. No shop signs, no storefronts, no text, no logos, no readable characters anywhere. A gentle breeze moves tree leaves. Warm golden light. Static camera. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.',
5:'A cinematic photorealistic vertical 9:16 video in Japan in 1995. Close-up of a childs open palm resting on a plain wooden table, holding a few plain coins. The palm and coins fill the frame. The background is a plain blank wall. No cards, no registers, no shops, no signs, no text, no logos, no readable characters anywhere. Warm light. Static camera. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.',
6:'A cinematic photorealistic vertical 9:16 video of a quiet Japanese street at early evening in 2005. The camera faces only a plain blank wall, a paved sidewalk, and a single street lamp glowing warmly. No storefronts, no shop signs, no logos, no text, no readable characters anywhere. No people. Static camera. Warm evening light. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.',
7:'A cinematic photorealistic vertical 9:16 video in Japan in 2005. Close-up of a plain wooden table surface with a simple shopping basket placed on it. The basket is plain and unbranded. The background is a plain blank wall. No cards, no registers, no signs, no text, no logos, no readable characters anywhere. Warm light. Static camera. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.',
8:'A cinematic photorealistic vertical 9:16 video of a Japanese street at dusk in 1985. The camera faces only the evening sky, tree silhouettes, and a single warm street lamp. No buildings with signs, no storefronts, no logos, no text, no readable characters anywhere. The last warm light fades from the sky. Static camera. Photorealistic Japanese cinematic realism. No narration, no dialogue, no spoken words.'
}
for n,t in newtexts.items():
    (regen/f'cut{n}_regen2.txt').write_text(t,encoding='utf-8')
    print('cut',n,'written',len(t))
