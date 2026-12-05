scoreboard players set #enraged rpg_lub 1
scoreboard players set #pinwheel_cd rpg_lub 400
function rpg:lufinal/fx/enrage/on
function rpg:lufinal/vo/say {id:"L21"}
# 逆圣化：场内魔化 >= 50 的玩家负负得正（+30% 伤害、免疫虚空触印至战终）
execute at @e[type=minecraft:marker,tag=rpg.lub.center,limit=1] as @e[type=minecraft:player,distance=..96,scores={rpg_taint=50..}] at @s run function rpg:lucifer_boss/p4/sanctify_player
