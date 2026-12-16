"""shorts-10 のカット別プロンプトを prompts.json / prompt_cutN.txt に書き出す。

正本は flow_prompts.md（§5）。文面を直すときは両方を合わせるか、ここを直して再生成する。
"""
import json
import pathlib

BASE = pathlib.Path('E:/syowa/anokoro/shorts-10/generation')

CUTS = [
    (1, 1985, "Vertical 9:16, 6 seconds, one continuous static shot. Japan, 1985, New Year's Eve "
              "in a Japanese living room. Low wooden kotatsu with a thick patterned quilt in the "
              "foreground, three mikan and a plain ceramic teapot on top. A paper shoji screen on "
              "the left. In the right corner stands a wood-grain CRT television facing away from "
              "the camera, only its wooden back and side visible. A red kerosene stove glows "
              "softly beside it. The room light dims very slowly from evening to night while the "
              "stove glow stays steady. Static tripod camera, no movement. Warm muted palette, "
              "fine 35mm film grain, soft halation. Photorealistic Japanese cinema realism. "
              "No people, no text, no logos, silent room."),
    (2, 1985, "Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1985. On the kotatsu "
              "quilt: three mikan, one peeled with its peel curled beside it, and a plain white "
              "ceramic teacup. The red-orange glow of a kerosene stove flickers very slowly across "
              "the quilt. Static macro camera, shallow depth of field, background softly out of "
              "focus showing tatami and a shoji screen. Warm low light, fine 35mm grain. "
              "Photorealistic Japanese cinema realism. No people, no hands, no text, silent room."),
    (3, 1995, "Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1995. On a wooden "
              "kotatsu tabletop: three mikan, a peeled one, a plain white plate with a few segments "
              "and a folded plain cloth. The cool blue-white flicker of a television just off-camera "
              "plays slowly across the wall and the quilt in the background. Static macro camera, "
              "shallow depth of field, no movement. Warm room light mixed with the cool spill, "
              "fine 35mm grain. Photorealistic Japanese cinema realism. No people, no hands, "
              "no text, no screen visible, silent room."),
    (4, 2005, "Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 2005. On a low "
              "kotatsu table: three mikan on a plain white plate and a small plain ceramic dish. "
              "A steady cool white light from a flat-screen television off-camera washes the wall, "
              "barely moving. Static macro camera, shallow depth of field, no movement. Clean "
              "neutral light, slightly cooler grade, fine grain. Photorealistic Japanese cinema "
              "realism. No people, no hands, no text, no screen visible, silent room."),
    (5, 2005, "Vertical 9:16, 6 seconds, one continuous static shot. Japan, 2005, New Year's Eve in "
              "a Japanese living room with light wood flooring. A low kotatsu with a plain modern "
              "quilt in the foreground, a thin black flat-screen television seen edge-on in the "
              "right corner, and a shoji-like window on the left showing distant city lights. The "
              "television glow stays steady; the city lights outside twinkle very slowly. Static "
              "tripod camera, no movement. Clean neutral grade, fine 35mm grain. Photorealistic "
              "Japanese cinema realism. No people, no text, no logos, silent room."),
    (6, None, "Vertical 9:16, 6 seconds, one continuous static shot. The same Japanese living room "
              "late at night on New Year's Eve, almost dark. The kotatsu quilt catches the last faint "
              "glow, distant city lights sit in the window on the left, the far corner is deep "
              "shadow. The light fades very slowly toward darkness while the window lights stay. "
              "Static tripod camera, identical framing to the opening shot. Heavy 35mm grain, soft "
              "halation. Photorealistic Japanese cinema realism. No people, no text, silent room."),
]


def main() -> None:
    BASE.mkdir(parents=True, exist_ok=True)
    rows = [{'cut': n, 'era': era, 'text': text} for n, era, text in CUTS]
    (BASE / 'prompts.json').write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    for n, _, text in CUTS:
        (BASE / f'prompt_cut{n}.txt').write_text(text, encoding='utf8')
    print(f'created {len(CUTS)} prompts')


if __name__ == '__main__':
    main()
