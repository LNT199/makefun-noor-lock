import os

ENTRY = """LOCK-OR-REDO:paste ID verbatim,edit [] only,never mirror-flip.
ID[NOOR] 70,long face,silver undercut shaved-L,brass round glasses,indigo coat#26356E/mustard scarf#C98A1B/red boots#A62B25,4-heads,gouache,thick ink.
1 SHEET F/¾/S/B+6 expressions+hands/glasses/boots,4 heroes;LoRA/adapter if offered,else img-ref .85CU/.65WS.
2 SHOT '[ID]+[1 action,1 emotion]@[place],[WS/MS/CU+push/pan],key-L 3200K,same palette' NEG 'new face/hair/outfit,glasses off,mirror,extra fingers,morph,photoreal,flicker';4-6s,lock 1st+last frame,I2V.
3 LEDGER shot|seed|ref|prop-hand|bg;same model,seed7100+shot#;next shot opens on prev last frame.
4 VOICE clone once,dialogue first,animate to audio,lip<80ms;ambience-28dB,music duck-18dB,SFX on action;-14LUFS/-1dBTP.
5 GATE 25/50/75%:glasses side,scarf,boots,ink=sheet or regen shot only,seed+1;no drift accepted.
6 FINISH denoise>deflicker>interp24fps>upscale1080x1920,H.264 16Mbps.
FIX drift=ref+.05;flicker=denoise-.05;morph=shorten shot;voice=reuse take,never re-clone."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
