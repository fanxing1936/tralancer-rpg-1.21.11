# L15 satan：哪一个是真的？连我都不在乎。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.satan.zh","fallback":"〖撒旦〗","color":"#DC4A3E","italic":false,"bold":true},{"translate":"rpg.lufinal.L15.zh","fallback":"哪一个是真的？连我都不在乎。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.satan.en","fallback":"Satan","color":"#DC4A3E","italic":false,"bold":true},{"text":": ","color":"#DC4A3E","bold":true},{"translate":"rpg.lufinal.L15.en","fallback":"Which one is real? Not even I care.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 130
scoreboard players set #subn rpg_lufinal 15
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l15 voice @s ~ ~ ~ 1 1
