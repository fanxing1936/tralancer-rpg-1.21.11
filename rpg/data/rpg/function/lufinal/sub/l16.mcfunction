# L16 satan：拿着吧。人类第一次就是这么开始的。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.satan.zh","fallback":"〖撒旦〗","color":"#DC4A3E","italic":false,"bold":true},{"translate":"rpg.lufinal.L16.zh","fallback":"拿着吧。人类第一次就是这么开始的。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.satan.en","fallback":"Satan","color":"#DC4A3E","italic":false,"bold":true},{"text":": ","color":"#DC4A3E","bold":true},{"translate":"rpg.lufinal.L16.en","fallback":"Take it. That is how it began the first time.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 144
scoreboard players set #subn rpg_lufinal 16
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l16 voice @s ~ ~ ~ 1 1
