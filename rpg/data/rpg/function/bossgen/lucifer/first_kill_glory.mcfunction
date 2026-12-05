execute if entity @s[tag=rpg.t.morningstar] run return 0
tag @s add rpg.t.morningstar
scoreboard players set #fk_any rpg_bg 1
loot give @s loot rpg:lufinal/begin_end
tellraw @s ["",{"text":"〖终战首杀〗","color":"#5FD68C","bold":true,"italic":false},{"text":"  你在哈米吉多顿击败了艾斯卡顿！获得称号【晨星终结者】与传说武器「始与终」。","color":"#9C9A94","bold":false,"italic":false}]
