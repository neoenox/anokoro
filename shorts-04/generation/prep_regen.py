import json, pathlib
d=json.load(open('E:/syowa/anokoro/shorts-04/generation/prompts.json',encoding='utf-8'))
base=pathlib.Path('E:/syowa/anokoro/shorts-04/generation/regen')
base.mkdir(exist_ok=True)
# Simplify actions for problem cuts: 2 (horizontal bar), 3 (swing), 6 (climb), 7 (slide)
repl = {
 2: ('ACTION: A child doing a backflip on the horizontal bar.', 'ACTION: A child standing still with both hands holding the horizontal bar, feet on the ground, no flipping, no swinging.'),
 3: ('ACTION: A child swinging on a swing.', 'ACTION: A child sitting still on a swing, both hands holding the chains, feet resting on the ground, no swinging.'),
 6: ('ACTION: A child climbing on the composite playground structure.', 'ACTION: A child standing still beside the composite playground structure, both feet on the ground, no climbing.'),
 7: ('ACTION: A child sliding down the slide with momentum.', 'ACTION: A child standing still at the top of the slide, both feet planted, no sliding.'),
}
for p in d:
    n=p['cut']; t=p['text']
    if n in repl:
        old,new=repl[n]
        if old in t: t=t.replace(old,new)
        else:
            # fallback: find ACTION sentence
            import re
            t=re.sub(r'ACTION: [^.]+[.]', new, t, count=1)
    (base/f'cut{n}_regen.txt').write_text(t,encoding='utf-8')
    print('cut',n,'written',len(t))
