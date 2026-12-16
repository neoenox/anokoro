import pathlib
p = pathlib.Path('E:/syowa/anokoro/shorts-07/generation/prompt_cut2.txt')
t = p.read_text(encoding='utf-8')
# add restriction: no labels on cartridges, no text on TV bezel, plain blank wall/console, no framed art with text
t = t.replace('No readable text. No brand logos.', 'No readable text. No brand logos. The game cartridge must be plain with NO label or text. The television must have NO brand name on its bezel and NO label on top. No framed picture or artwork with any text. Plain blank walls.')
p.write_text(t, encoding='utf-8')
print('cut2 prompt updated')
