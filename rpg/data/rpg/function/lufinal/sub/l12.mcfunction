# L12 lucifer：不……这不是我的形体——
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L12.zh","fallback":"不……这不是我的形体——","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L12.en","fallback":"No. This is not my form—","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 93
scoreboard players set #subn rpg_lufinal 12
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l12 voice @s ~ ~ ~ 1 1
