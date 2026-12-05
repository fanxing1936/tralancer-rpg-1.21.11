# L17 michael：我认得这股力——它从来不属于你。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.michael.zh","fallback":"〖米迦勒〗","color":"#FFD85A","italic":false,"bold":true},{"translate":"rpg.lufinal.L17.zh","fallback":"我认得这股力——它从来不属于你。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.michael.en","fallback":"Michael","color":"#FFD85A","italic":false,"bold":true},{"text":": ","color":"#FFD85A","bold":true},{"translate":"rpg.lufinal.L17.en","fallback":"I know this strength. It was never yours.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 98
scoreboard players set #subn rpg_lufinal 17
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l17 voice @s ~ ~ ~ 1 1
