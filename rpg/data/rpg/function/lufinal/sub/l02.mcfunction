# L02 lucifer：七柱的权，本就出自我的名。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L02.zh","fallback":"七柱的权，本就出自我的名。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L02.en","fallback":"Every pillar's power was named by me.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 82
scoreboard players set #subn rpg_lufinal 2
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l02 voice @s ~ ~ ~ 1 1
