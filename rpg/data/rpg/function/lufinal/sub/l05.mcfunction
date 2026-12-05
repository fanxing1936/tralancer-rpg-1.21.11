# L05 michael：叛乱者，你又站在了众生之上。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.michael.zh","fallback":"〖米迦勒〗","color":"#FFD85A","italic":false,"bold":true},{"translate":"rpg.lufinal.L05.zh","fallback":"叛乱者，你又站在了众生之上。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.michael.en","fallback":"Michael","color":"#FFD85A","italic":false,"bold":true},{"text":": ","color":"#FFD85A","bold":true},{"translate":"rpg.lufinal.L05.en","fallback":"Rebel. Once again you stand above them all.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 84
scoreboard players set #subn rpg_lufinal 5
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l05 voice @s ~ ~ ~ 1 1
