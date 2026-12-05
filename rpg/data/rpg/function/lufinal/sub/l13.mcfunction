# L13 antichrist：权归我，力归我。此身，名为撒旦。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.antichrist.zh","fallback":"〖敌基督〗","color":"#8B1A1A","italic":false,"bold":true},{"translate":"rpg.lufinal.L13.zh","fallback":"权归我，力归我。此身，名为撒旦。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.antichrist.en","fallback":"The Antichrist","color":"#8B1A1A","italic":false,"bold":true},{"text":": ","color":"#8B1A1A","bold":true},{"translate":"rpg.lufinal.L13.en","fallback":"The authority is mine. The strength is mine. This body is called Satan.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 158
scoreboard players set #subn rpg_lufinal 13
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l13 voice @s ~ ~ ~ 1 1
