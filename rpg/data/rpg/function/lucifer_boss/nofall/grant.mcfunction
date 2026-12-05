# as 位于 rpg:abyss 或 rpg:abyss_pit 内的玩家：给予 30 秒免摔伤并播 U05
scoreboard players set @s rpg_lub_nf 600
scoreboard players set #nf_on rpg_lub 1
attribute @s minecraft:fall_damage_multiplier modifier remove rpg:lufinal_nofall
attribute @s minecraft:fall_damage_multiplier modifier add rpg:lufinal_nofall -1 add_multiplied_total
function rpg:lufinal/say/u05
