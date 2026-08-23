import random

def upgrade_damage(player):
    player.weapon.damage = round(player.weapon.damage * 1.15)

def upgrade_fire_rate(player):
    player.weapon.cooldown /= 1.15

def upgrade_max_hp(player):
    player.max_hp += 25
    player.hp += 25

def upgrade_crit_chance(player):
    player.weapon.crit_chance = min(1.0, player.weapon.crit_chance + 0.10)

def upgrade_move_speed(player):
    player.base_speed *= 1.15

def upgrade_armor(player):
    player.armor += 10

def upgrade_xp_gain(player):
    player.xp_multiplier *= 1.15

def upgrade_money_gain(player):
    player.money_multiplier *= 1.20

def upgrade_projectile_count(player):
    player.weapon.projectile_count += 1

def upgrade_penetration(player):
    player.weapon.penetration += 1


UPGRADE_POOL = [
    {"name": "+15% Damage", "description": "Increase weapon damage", "apply": upgrade_damage},
    {"name": "+20% Fire Rate", "description": "Increase wepon shooting speed", "apply": upgrade_fire_rate},
    {"name": "+25 HP", "description": "Health up", "apply": upgrade_max_hp},
    {"name": "+10% Critical Chance", "description": "Increase chance for critical hits", "apply": upgrade_crit_chance},
    {"name": "+15% Movement Speed", "description": "Increase player movment speed", "apply": upgrade_move_speed},
    {"name": "+10 Armor", "description": "Player take less damage", "apply": upgrade_armor},
    {"name": "+15% XP Gain", "description": "Gain more exp from killing enemies", "apply": upgrade_xp_gain},
    {"name": "+20% Money Gain", "description": "Gain more money from killing enemies", "apply": upgrade_money_gain},
    {"name": "+1 Projectile", "description": "Increase amount of bullets", "apply": upgrade_projectile_count},
    {"name": "+1 Penetration", "description": "Bullet can pierce through more targets", "apply": upgrade_penetration},
]

def get_random_upgrades(count=3):
    return random.sample(UPGRADE_POOL, count)