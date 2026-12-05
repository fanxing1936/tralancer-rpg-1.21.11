"""路西法终战配乐转码：_tools/lufinal_ref/bgm_src/ 的原件 → _tools/bgm_ref/lucifer3|lucifer4|lucifer_end.ogg。

    python convert_lufinal_bgm.py

用户 2026-12-05 同意下载这三首（OpenGameArt，CC-BY 3.0，来源见 bgm_ref/SOURCES.md）。
做法同 convert_prologue_bgm.py：只换格式（MP3 → Ogg Vorbis），不剪辑、不淡入淡出、不改音量；原本就是 Ogg 的原样拷贝。
"""
import os
import shutil

import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "lufinal_ref", "bgm_src")
DST = os.path.join(HERE, "bgm_ref")
JOBS = [("chapel_of_hate.mp3", "lucifer3.ogg"), ("the_fall_of_arcana.mp3", "lucifer4.ogg")]
COPY = [("death_is_just_another_path.ogg", "lucifer_end.ogg")]


def main():
    for a, b in JOBS:
        data, sr = sf.read(os.path.join(SRC, a), always_2d=True, dtype="float32")
        out = os.path.join(DST, b)
        with sf.SoundFile(out, "w", sr, data.shape[1], format="OGG", subtype="VORBIS", compression_level=0.4) as fh:
            for i in range(0, len(data), 4096):
                fh.write(data[i:i + 4096])
        info = sf.info(out)
        print("%-16s %6.1f s  %d Hz %dch  %5d KB" % (b, info.duration, info.samplerate, info.channels, os.path.getsize(out) // 1024))
        assert abs(info.duration - len(data) / float(sr)) < 0.1, b
    for a, b in COPY:
        shutil.copyfile(os.path.join(SRC, a), os.path.join(DST, b))
        print("%-16s %6.1f s  copied as is" % (b, sf.info(os.path.join(DST, b)).duration))


if __name__ == "__main__":
    main()
