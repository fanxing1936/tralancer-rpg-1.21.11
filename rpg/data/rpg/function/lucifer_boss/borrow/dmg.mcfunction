# 宏参数：a10（原伤害×10 整数）, t（伤害类型）；按 #borrow_pct rpg_lub（百分比）缩放。
$scoreboard players set #bd rpg_lub $(a10)
scoreboard players operation #bd rpg_lub *= #borrow_pct rpg_lub
scoreboard players set #k rpg_lub 100
scoreboard players operation #bd rpg_lub /= #k rpg_lub
# 虚空触印（rpg_lub_vm >= 1 且未逆圣化）：受到的伤害 +25%
execute if score @s rpg_lub_vm matches 1.. unless entity @s[tag=rpg.lub.sanct] run function rpg:lucifer_boss/borrow/vm_mul
execute if score #bd rpg_lub matches ..4 run scoreboard players set #bd rpg_lub 5
scoreboard players operation #bi rpg_lub = #bd rpg_lub
scoreboard players set #k rpg_lub 10
scoreboard players operation #bi rpg_lub /= #k rpg_lub
scoreboard players operation #bf rpg_lub = #bd rpg_lub
scoreboard players operation #bf rpg_lub %= #k rpg_lub
execute store result storage rpg:lub_m bd.i int 1 run scoreboard players get #bi rpg_lub
execute store result storage rpg:lub_m bd.f int 1 run scoreboard players get #bf rpg_lub
$data modify storage rpg:lub_m bd.t set value "$(t)"
function rpg:lucifer_boss/borrow/dmg_apply with storage rpg:lub_m bd
