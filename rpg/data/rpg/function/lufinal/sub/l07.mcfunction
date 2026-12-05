# L07 lucifer：尝一口吧。你们本来就想要。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L07.zh","fallback":"尝一口吧。你们本来就想要。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L07.en","fallback":"Taste it. You always wanted to.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 78
scoreboard players set #subn rpg_lufinal 7
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l07 voice @s ~ ~ ~ 1 1
