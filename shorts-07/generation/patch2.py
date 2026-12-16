import pathlib
p = pathlib.Path('E:/syowa/anokoro/shorts-07/generation/prompt_cut2.txt')
t = p.read_text(encoding='utf-8')
# replace LOCATION with close-up of console, TV out of frame
old = t[t.find('LOCATION:'):t.find('SEASON AND TIME:')]
new = 'LOCATION: A close-up of a plain gray game console on a low wooden table in a traditional Japanese room with tatami mats. NO television in frame. Plain blank wall background. '
t = t.replace(old, new)
t = t.replace('No readable text. No brand logos.', 'No readable text. No brand logos. No television visible in the frame. No screens. No VCR. No stereo system. Plain blank wall. No framed picture.')
p.write_text(t, encoding='utf-8')
print('cut2 r3 prompt written')
