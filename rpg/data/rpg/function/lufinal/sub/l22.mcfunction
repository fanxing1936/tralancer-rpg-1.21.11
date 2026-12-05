# L22 michael：站稳。我的羽翼在你们脚下。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.michael.zh","fallback":"〖米迦勒〗","color":"#FFD85A","italic":false,"bold":true},{"translate":"rpg.lufinal.L22.zh","fallback":"站稳。我的羽翼在你们脚下。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.michael.en","fallback":"Michael","color":"#FFD85A","italic":false,"bold":true},{"text":": ","color":"#FFD85A","bold":true},{"translate":"rpg.lufinal.L22.en","fallback":"Stand firm. My wings are beneath your feet.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 102
scoreboard players set #subn rpg_lufinal 22
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l22 voice @s ~ ~ ~ 1 1
