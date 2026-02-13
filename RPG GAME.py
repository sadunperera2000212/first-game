import random

# --- Simple Text RPG ---

player = {
    "name": "",
    "hp": 30,
    "max_hp": 30,
    "atk": 6,
    "gold": 10,
    "potions": 1,
    "level": 1,
    "xp": 0
}

def clamp_hp():
    if player["hp"] > player["max_hp"]:
        player["hp"] = player["max_hp"]

def show_status():
    print("\n=== STATUS ===")
    print(f"Name: {player['name']} | Level: {player['level']} | XP: {player['xp']}/10")
    print(f"HP: {player['hp']}/{player['max_hp']} | ATK: {player['atk']}")
    print(f"Gold: {player['gold']} | Potions: {player['potions']}")
    print("==============\n")

def level_up_if_needed():
    while player["xp"] >= 10:
        player["xp"] -= 10
        player["level"] += 1
        player["max_hp"] += 5
        player["atk"] += 1
        player["hp"] = player["max_hp"]
        print("🌟 LEVEL UP! 🌟")
        print(f"You are now Level {player['level']}!")
        print(f"Max HP increased to {player['max_hp']} and ATK increased to {player['atk']}.\n")

def make_enemy():
    # scale enemies a little with level
    base_hp = random.randint(10, 16) + (player["level"] - 1) * 2
    base_atk = random.randint(3, 5) + (player["level"] - 1) // 2
    names = ["Slime", "Goblin", "Wolf", "Bandit", "Skeleton"]
    return {
        "name": random.choice(names),
        "hp": base_hp,
        "atk": base_atk,
        "gold_drop": random.randint(5, 12) + (player["level"] - 1),
        "xp_drop": random.randint(3, 6)
    }

def use_potion():
    if player["potions"] <= 0:
        print("❌ You have no potions!")
        return False
    heal = random.randint(10, 16)
    player["potions"] -= 1
    player["hp"] += heal
    clamp_hp()
    print(f"🧪 You used a potion and healed {heal} HP! (HP: {player['hp']}/{player['max_hp']})")
    return True

def shop():
    while True:
        print("\n🏪 SHOP")
        print("1) Buy Potion (8 gold)")
        print("2) Upgrade Weapon (+2 ATK) (20 gold)")
        print("3) Upgrade Armor (+8 Max HP) (20 gold)")
        print("4) Leave Shop")
        print(f"Your Gold: {player['gold']}\n")

        choice = input("Choose: ").strip()

        if choice == "1":
            if player["gold"] >= 8:
                player["gold"] -= 8
                player["potions"] += 1
                print("✅ You bought 1 potion.")
            else:
                print("❌ Not enough gold.")
        elif choice == "2":
            if player["gold"] >= 20:
                player["gold"] -= 20
                player["atk"] += 2
                print("⚔️ Weapon upgraded! ATK increased.")
            else:
                print("❌ Not enough gold.")
        elif choice == "3":
            if player["gold"] >= 20:
                player["gold"] -= 20
                player["max_hp"] += 8
                player["hp"] += 8
                clamp_hp()
                print("🛡️ Armor upgraded! Max HP increased.")
            else:
                print("❌ Not enough gold.")
        elif choice == "4":
            print("You left the shop.")
            return
        else:
            print("Invalid choice.")

def fight():
    enemy = make_enemy()
    print(f"\n⚠️ A wild {enemy['name']} appears!")
    print(f"{enemy['name']} HP: {enemy['hp']} | ATK: {enemy['atk']}\n")

    while enemy["hp"] > 0 and player["hp"] > 0:
        print(f"Your HP: {player['hp']}/{player['max_hp']} | Enemy HP: {enemy['hp']}")
        print("1) Attack")
        print("2) Use Potion")
        print("3) Run (50% chance)\n")

        choice = input("Choose: ").strip()

        if choice == "1":
            dmg = random.randint(player["atk"] - 2, player["atk"] + 2)
            if dmg < 1:
                dmg = 1
            enemy["hp"] -= dmg
            print(f"🗡️ You hit {enemy['name']} for {dmg} damage!")

        elif choice == "2":
            use_potion()

        elif choice == "3":
            if random.random() < 0.5:
                print("🏃 You escaped!")
                return
            else:
                print("❌ You failed to run!")

        else:
            print("Invalid choice!")
            continue

        # Enemy turn if still alive
        if enemy["hp"] > 0:
            edmg = random.randint(enemy["atk"] - 1, enemy["atk"] + 2)
            if edmg < 1:
                edmg = 1
            player["hp"] -= edmg
            print(f"💥 {enemy['name']} hits you for {edmg} damage!")

    if player["hp"] <= 0:
        print("\n💀 You were defeated...")
        return "dead"

    print(f"\n✅ You defeated the {enemy['name']}!")
    player["gold"] += enemy["gold_drop"]
    player["xp"] += enemy["xp_drop"]
    print(f"🪙 You got {enemy['gold_drop']} gold and ⭐ {enemy['xp_drop']} XP!")
    level_up_if_needed()
    return "win"

def rest():
    cost = 5
    print(f"\n🛏️ Resting costs {cost} gold and heals you to full.")
    if player["gold"] < cost:
        print("❌ Not enough gold to rest.")
        return
    player["gold"] -= cost
    player["hp"] = player["max_hp"]
    print("😌 You are fully healed!")

def main():
    print("🧙 Simple Text RPG")
    player["name"] = input("Enter your hero name: ").strip() or "Hero"
    print(f"\nWelcome, {player['name']}!")

    while True:
        if player["hp"] <= 0:
            print("\nGAME OVER.")
            break

        show_status()
        print("Choose an action:")
        print("1) Explore (Fight)")
        print("2) Shop")
        print("3) Rest")
        print("4) Quit\n")

        choice = input("Choose: ").strip()

        if choice == "1":
            result = fight()
            if result == "dead":
                print("\nGAME OVER.")
                break
        elif choice == "2":
            shop()
        elif choice == "3":
            rest()
        elif choice == "4":
            print("Bye! 👋")
            break
        else:
            print("Invalid choice.")

main()
