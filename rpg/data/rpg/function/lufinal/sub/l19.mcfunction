# L19 eschaton：我是结束。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.eschaton.zh","fallback":"〖艾斯卡顿〗","color":"#A98BFF","italic":false,"bold":true},{"translate":"rpg.lufinal.L19.zh","fallback":"我是结束。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.eschaton.en","fallback":"The Eschaton","color":"#A98BFF","italic":false,"bold":true},{"text":": ","color":"#A98BFF","bold":true},{"translate":"rpg.lufinal.L19.en","fallback":"I am the end.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 81
scoreboard players set #subn rpg_lufinal 19
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l19 voice @s ~ ~ ~ 1 1
