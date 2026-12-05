# L10 lucifer：把我的力……还给我。今日，我当为龙。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.who.lucifer.zh","fallback":"〖路西法〗","color":"#F2E6B8","italic":false,"bold":true},{"translate":"rpg.lufinal.L10.zh","fallback":"把我的力……还给我。今日，我当为龙。","color":"#FFFFFF","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.who.lucifer.en","fallback":"Lucifer","color":"#F2E6B8","italic":false,"bold":true},{"text":": ","color":"#F2E6B8","bold":true},{"translate":"rpg.lufinal.L10.en","fallback":"Give me back my strength. Today, I become the dragon.","color":"#D8D2C4","italic":false}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 106
scoreboard players set #subn rpg_lufinal 10
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l10 voice @s ~ ~ ~ 1 1
