#!/usr/bin/env python3
"""Sable Lock-Look: write the character-consistency formula.

One original character (Sable) held on model by a verbatim ID block,
fixed seed and reference weights, one locked voice, and a freeze-frame
gate -- dense enough to run end to end inside 1,000 characters.
"""

import os
from pathlib import Path

ENTRY = """SABLE LOCK (original)
1 SHEET:front/side/back/¾,6 faces,3 poses. ID verbatim:'Sable,12,4 heads tall,amber eyes,black ?-hair-loop,freckle triangle left cheek,mustard coat #E8A812,teal scarf #0E7C7B,red boots,brass key.'
2 SHOT=[ID]+[action+emotion]+[cam lens/angle/move]+[light/colour]+[flat2D,outline,cel];neg:extra fingers,new outfit,changed hair,text/watermark,face morph.
3 LOCK:seed 4217 all shots,refs char .85/style .4,LoRA sable_v1 if avail,wardrobe/props fixed,bg plate/location,end pose=next start(match-cut,≤6f fade).
4 VOICE:TTS/clone 'Sable-01' only,bright alto +2st,150wpm,same seed;≤12 words,voice first,lip-sync(close m/b/p);room tone -30dB,music -18dB duck -6dB under speech,SFX only on contact(key,boots).
5 FINISH:deflicker+denoise→upscale 720→1440p,interpolate 24fps;export 1920×1080 H.264 16Mbps,-14LUFS. GATE 1st/mid/last frame:loop,freckles,coat,scarf,key else regen shot.
FIX drift→ref .9,≤4s;outfit→wardrobe still+neg;lip lag→-80ms;flicker→less motion;bg→same plate+seed."""


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
