const fs = require('node:fs');
const prompts = JSON.parse(fs.readFileSync('E:/syowa/anokoro/shorts-02/generation/prompts.json','utf8'));
const only = process.argv[2] ? process.argv[2].split(',').map(Number) : prompts.map(p=>p.cut);
(async () => {
  for (const p of prompts) {
    if (!only.includes(p.cut)) continue;
    const payload = {
      prompt: {
        "1": {
          class_type: "FreeVideoGenerate",
          inputs: {
            text: p.text,
            width: 544, height: 960, seconds: 5,
            seed: 2026120300 + p.cut,
            two_pass: true, base_steps: 8, refine_steps: 3,
            preview: false, force_regenerate: true,
            continue_from: "", refine_from: "", frames: 0,
            first_frame_reference: false, voice_reference: false,
            hide_tail: false, step_cache: "none",
            upscale_factor: "2", allow_empty_prompt: false,
            upscale_from: "", upscale_to: "", fast_mode: "none"
          }
        }
      }
    };
    const res = await fetch('http://127.0.0.1:8188/prompt', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const body = await res.text();
    console.log('CUT', p.cut, res.status, body.slice(0,300));
  }
})().catch(e => { console.error(e); process.exit(1); });