# L03 lucifer：看清楚——谁坐在王座上。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L03.zh","fallback":"看清楚——谁坐在王座上。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L03.en","fallback":"Look well. See who sits upon the throne.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 88
scoreboard players set #subn rpg_lufinal 3
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l03 voice @s ~ ~ ~ 1 1
