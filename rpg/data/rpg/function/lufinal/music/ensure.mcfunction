# 血条换到第 3/4 段时：曲子没在放就放（跳过过场、调试直接开打）
$execute unless score #bgm_n rpg_lufinal matches $(n) run function rpg:lufinal/music/play/$(n)
