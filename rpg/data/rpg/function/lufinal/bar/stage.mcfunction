# 血条横幅换成第 n 阶段的图案（宏 n）；三、四段的分档在 tick 里按血量换
$scoreboard players set #bar rpg_lufinal $(n)
scoreboard players set #barstep rpg_lufinal -1
function rpg:lufinal/bar/update
