stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer1
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer2
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer3
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.lucifer4
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_waves
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_intro
stopsound @a[tag=rpg.luf.cut] record rpg:bgm.prologue_michael
scoreboard players set #bgm_n rpg_lufinal 0
function rpg:lufinal/music/play {n:4}
title @a[tag=rpg.luf.cut] times 10 50 20
title @a[tag=rpg.luf.cut] subtitle {"text": "𝔗𝔥𝔢 𝔈𝔰𝔠𝔥𝔞𝔱𝔬𝔫", "color": "#8F7430"}
title @a[tag=rpg.luf.cut] title {"text": "艾斯卡顿", "color": "#A98BFF", "bold": true}
