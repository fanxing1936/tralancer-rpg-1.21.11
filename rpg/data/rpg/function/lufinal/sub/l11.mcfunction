# L11 satan：你的力？千年前就已是我的了。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.satan.zh","fallback":"〖撒旦〗","color":"#DC4A3E","italic":false,"bold":true},{"translate":"rpg.lufinal.L11.zh","fallback":"你的力？千年前就已是我的了。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.satan.en","fallback":"Satan","color":"#DC4A3E","italic":false,"bold":true},{"text":": ","color":"#DC4A3E","bold":true},{"translate":"rpg.lufinal.L11.en","fallback":"Your strength? It has been mine for a thousand years.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 142
scoreboard players set #subn rpg_lufinal 11
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l11 voice @s ~ ~ ~ 1 1
