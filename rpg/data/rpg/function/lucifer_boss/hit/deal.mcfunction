# BOSS/召唤物对玩家造成伤害（宏参数 a, t）：自动结算四阶段虚空触印 +25%（逆圣化免疫触印）。
$scoreboard players set #bd rpg_lub $(a)
scoreboard players set #k rpg_lub 10
scoreboard players operation #bd rpg_lub *= #k rpg_lub
execute if score @s rpg_lub_vm matches 1.. unless entity @s[tag=rpg.lub.sanct] run function rpg:lucifer_boss/borrow/vm_mul
scoreboard players operation #bi rpg_lub = #bd rpg_lub
scoreboard players set #k rpg_lub 10
scoreboard players operation #bi rpg_lub /= #k rpg_lub
scoreboard players operation #bf rpg_lub = #bd rpg_lub
scoreboard players operation #bf rpg_lub %= #k rpg_lub
execute store result storage rpg:lub_m bd.i int 1 run scoreboard players get #bi rpg_lub
execute store result storage rpg:lub_m bd.f int 1 run scoreboard players get #bf rpg_lub
$data modify storage rpg:lub_m bd.t set value "$(t)"
function rpg:lucifer_boss/hit/deal_apply with storage rpg:lub_m bd
