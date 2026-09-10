import random

def upgrade_damage(player):
    player.weapon.damage = round(player.weapon.damage * 1.15)
    player.weapon.upgrades_count["damage"] += 1

def upgrade_fire_rate(player):
    player.weapon.cooldown /= 1.15
    player.weapon.upgrades_count["fire rate"] += 1

def upgrade_max_hp(player):
    player.max_hp += 25
    player.hp += 25
    player.upgrades_count["hp"] += 1

def upgrade_crit_chance(player):
    player.weapon.crit_chance = min(1.0, player.weapon.crit_chance + 0.10)
    player.weapon.upgrades_count["critical chance"] += 1

def upgrade_move_speed(player):
    player.base_speed *= 1.15
    player.upgrades_count["movement speed"] += 1

def upgrade_armor(player):
    player.armor += 10
    player.upgrades_count["armor"] += 1

def upgrade_xp_gain(player):
    player.xp_multiplier *= 1.15
    player.upgrades_count["xp"] += 1

def upgrade_money_gain(player):
    player.money_multiplier *= 1.20
    player.upgrades_count["money"] += 1

def upgrade_projectile_count(player):
    player.weapon.projectile_count += 1
    player.weapon.upgrades_count["projectile count"] += 1

def upgrade_penetration(player):
    player.weapon.penetration += 1
    player.weapon.upgrades_count["penetration"] += 1


UPGRADE_POOL = [
    {"name": "+15% Damage", "description": "Increase weapon damage", "apply": upgrade_damage, "key": "damage"},
    {"name": "+20% Fire Rate", "description": "Increase wepon shooting speed", "apply": upgrade_fire_rate, "key": "fire rate"},
    {"name": "+25 HP", "description": "Health up", "apply": upgrade_max_hp, "key": "hp"},
    {"name": "+10% Critical Chance", "description": "Increase chance for critical hits", "apply": upgrade_crit_chance, "key": "critical chance"},
    {"name": "+15% Movement Speed", "description": "Increase player movment speed", "apply": upgrade_move_speed, "key": "movement speed"},
    {"name": "+10 Armor", "description": "Player take less damage", "apply": upgrade_armor, "key": "armor"},
    {"name": "+15% XP Gain", "description": "Gain more exp from killing enemies", "apply": upgrade_xp_gain, "key": "xp"},
    {"name": "+20% Money Gain", "description": "Gain more money from killing enemies", "apply": upgrade_money_gain, "key": "money"},
    {"name": "+1 Projectile", "description": "Increase amount of bullets", "apply": upgrade_projectile_count, "key": "projectile count"},
    {"name": "+1 Penetration", "description": "Bullet can pierce through more targets", "apply": upgrade_penetration, "key": "penetration"},
]

def get_random_upgrades(player, count=3):
    available_upgrades = []

    entities = [player, player.weapon]

    for upgrade in UPGRADE_POOL:
        key = upgrade["key"]

        for entity in entities:
            if key in entity.upgrades_cap:
                cap = entity.upgrades_cap[key]
                current = entity.upgrades_count[key]

                if cap is None or current < cap:
                    available_upgrades.append(upgrade)

                break

    return random.sample(
        available_upgrades,
        min(count, len(available_upgrades))
    )

def append_new_upgrades(entity, new_upgrade_pool):
    for upgrade in UPGRADE_POOL:
        key = upgrade["key"]

        if key not in entity.upgrades_cap:
            continue

        cap = entity.upgrades_cap[key]
        count = entity.upgrades_count[key]

        if cap is not None and count >= cap:
            continue

        new_upgrade_pool.append(upgrade)

    return new_upgrade_pool