# L18 narrator：天上显出了生命之树，那个看不见的节点亮了起来。
function rpg:lufinal/aud
bossbar set rpg:lufinal_zh name [{"translate":"rpg.lufinal.L18.zh","fallback":"天上显出了生命之树，那个看不见的节点亮了起来。","color":"#BFB8A8","italic":false}]
bossbar set rpg:lufinal_en name [{"translate":"rpg.lufinal.L18.en","fallback":"The Tree of Life appeared in the sky, and the hidden node began to shine.","color":"#BFB8A8","italic":true}]
bossbar set rpg:lufinal_zh visible true
bossbar set rpg:lufinal_en visible true
scoreboard players set #sub rpg_lufinal 132
scoreboard players set #subn rpg_lufinal 18
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:vo.lufinal.l18 voice @s ~ ~ ~ 1 1
