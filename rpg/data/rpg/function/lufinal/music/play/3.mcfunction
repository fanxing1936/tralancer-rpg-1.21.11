# 第 3 阶段的曲子（循环，5224 刻一遍）
stopsound @a record rpg:bgm.lucifer1
stopsound @a record rpg:bgm.lucifer2
stopsound @a record rpg:bgm.lucifer3
stopsound @a record rpg:bgm.lucifer4
function rpg:lufinal/aud
scoreboard players set #bgm_n rpg_lufinal 3
scoreboard players set #bgm_t rpg_lufinal 5224
execute as @a[tag=rpg.luf.aud] at @s run playsound rpg:bgm.lucifer3 record @s ~ ~ ~ 1 1
