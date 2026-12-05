# L24 lucifer：……拿去。这一次，我服从。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L24.zh","fallback":"……拿去。这一次，我服从。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L24.en","fallback":"Take it. This time, I obey.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 73
scoreboard players set #subn rpg_lufinal 24
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l24 voice @s ~ ~ ~ 1 1
