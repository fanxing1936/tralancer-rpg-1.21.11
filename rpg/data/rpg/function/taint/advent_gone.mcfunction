# 时候到了，它自己散掉 —— 不是被你打退的。
#
# 先把探针一起收走：自己散掉的**不炸**，炸的只有被打死的。
# 别西卜外观（add_beelzebub.py）
# 利维坦外观（add_leviathan_model.py）
# 玛门外观（add_mammon_model.py）
# 萨麦尔外观（add_samael_model.py）
# 贝利尔外观（add_belial_model.py）
# 亚巴顿外观（add_abaddon_model.py）
execute if entity @s[tag=rpg.ab] run playsound rpg:abaddon.crown hostile @a[distance=..32] ~ ~ ~ 1.2 0.7
execute if entity @s[tag=rpg.bll] at @s run playsound rpg:belial_lord.death hostile @a[distance=..32] ~ ~ ~ 1.2 0.8
execute if entity @s[tag=rpg.sml] at @s run playsound rpg:samael_lord.death hostile @a[distance=..32] ~ ~ ~ 1.2 0.8
execute if entity @s[tag=rpg.mml] at @s run playsound rpg:mammon_lord.retreat hostile @a[distance=..32] ~ ~ ~ 1.2 0.8
execute if entity @s[tag=rpg.lv] run playsound rpg:leviathan.laugh hostile @a[distance=..32] ~ ~ ~ 1.2 0.7
execute if entity @s[tag=rpg.bz] run playsound rpg:beelzebub.poff hostile @a[distance=..32] ~ ~ ~ 1.2 1
execute if entity @s[tag=rpg.bz] run playsound rpg:beelzebub.teleport_out hostile @a[distance=..32] ~ ~ ~ 1.2 0.8
execute on passengers run kill @s
particle sculk_soul ~ ~1 ~ 0.5 0.9 0.5 0.08 60
particle large_smoke ~ ~1 ~ 0.4 0.8 0.4 0.05 40
particle squid_ink ~ ~1 ~ 0.4 0.8 0.4 0.05 30
playsound minecraft:entity.evoker.death hostile @a[distance=..32] ~ ~ ~ 1 0.6
# 首领调度：王座领主消散留余烬（add_bossgen.py）
function rpg:bossgen/throne/on_despawn
execute as @a[tag=rpg.gd.was_full,distance=..64,gamemode=!spectator] run function rpg:guide/hooks/taint_survived
kill @s
