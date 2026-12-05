# L25 narrator：那迷惑他们的魔鬼被扔在硫磺的火湖里。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.L25.zh","fallback":"那迷惑他们的魔鬼被扔在硫磺的火湖里。","color":"#BFB8A8","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.L25.en","fallback":"And the devil that deceived them was cast into the lake of fire and brimstone.","color":"#BFB8A8","italic":true}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 125
scoreboard players set #subn rpg_lufinal 25
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l25 voice @s ~ ~ ~ 1 1
