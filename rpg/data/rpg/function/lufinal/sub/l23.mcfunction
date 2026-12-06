# L23 michael：千年前我镇压的叛乱……原来不在你身上，路西法。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.michael.zh","fallback":"〖米迦勒〗","color":"#FFD85A","italic":false,"bold":true},{"translate":"rpg.lufinal.L23.zh","fallback":"千年前我镇压的叛乱……原来不在你身上，路西法。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.michael.en","fallback":"Michael","color":"#FFD85A","italic":false,"bold":true},{"text":": ","color":"#FFD85A","bold":true},{"translate":"rpg.lufinal.L23.en","fallback":"The rebellion I crushed a thousand years ago was never in you, Lucifer.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 104
scoreboard players set #subn rpg_lufinal 23
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l23 voice @s ~ ~ ~ 1 1
