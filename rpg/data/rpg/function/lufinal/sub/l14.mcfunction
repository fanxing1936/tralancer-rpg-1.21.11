# L14 satan：互相吞噬吧，我的七个孩子。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.satan.zh","fallback":"〖撒旦〗","color":"#DC4A3E","italic":false,"bold":true},{"translate":"rpg.lufinal.L14.zh","fallback":"互相吞噬吧，我的七个孩子。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.satan.en","fallback":"Satan","color":"#DC4A3E","italic":false,"bold":true},{"text":": ","color":"#DC4A3E","bold":true},{"translate":"rpg.lufinal.L14.en","fallback":"Devour one another, my seven children.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 121
scoreboard players set #subn rpg_lufinal 14
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l14 voice @s ~ ~ ~ 1 1
