# L21 eschaton：上帝开启了世界。由我来结束它。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.eschaton.zh","fallback":"〖艾斯卡顿〗","color":"#A98BFF","italic":false,"bold":true},{"translate":"rpg.lufinal.L21.zh","fallback":"上帝开启了世界。由我来结束它。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.eschaton.en","fallback":"The Eschaton","color":"#A98BFF","italic":false,"bold":true},{"text":": ","color":"#A98BFF","bold":true},{"translate":"rpg.lufinal.L21.en","fallback":"God began the world. I will end it.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 109
scoreboard players set #subn rpg_lufinal 21
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l21 voice @s ~ ~ ~ 1 1
