import os

TEXT = """CANON PASSPORT - reusable formula: original animated hero recognizable every scene/shot/expression/pose/line.
1 BUILD reference sheet: front/side/3-4/back, 6 expressions/4 poses/hands/props. Identity anchors verbatim: face+scar, hair+hex, outfit+shoes, 4 palette hexes, head:body proportions. Sheet+3 stills=references; LoRA/adapter or image-reference.
2 LOCK: anchors first, same seed/wardrobe/props/background, match-cut transitions. Slots [character][action][camera][lighting][style] negative:[new face/hair/outfit, extra fingers, text].
3 SOUND: voice profile (age/pitch/accent,150wpm), fixed TTS/actor settings, dialogue timed to beats, lip-sync, ambience -28dB, 3-note music motif, SFX per action.
4 FINISH 24fps: 2x upscale 1920x1080, frame-interpolate pans only, re-render artifact/flicker/drift frames, +reference weight; export H.264 CRF16/AAC192k/-14LUFS.
5 FIX checklist: drift +0.1 weight; outfit re-paste anchors; voice reuse; flicker denoise/stabilize; lips shift 2 frames."""


def main():
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text must be 1-1000 characters")
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
