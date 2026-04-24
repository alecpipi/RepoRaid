"""
Implementation of combat() for Issue #7 - $2000 bounty
Space Game Combat System
"""

import random
import time


class Player:
    """Player character in the space game."""
    
    def __init__(self):
        self.health = 100
        self.fuel = 50
        self.gold = 0
        self.items = []
        self.oxygen = 100
        self.xp = 0
        self.level = 1
    
    def check_status(self):
        """Displays current player status."""
        print("\n" + "="*50)
        print(f"{'PLAYER STATUS':^50}")
        print("="*50)
        print(f"Health: {self.health}/100")
        print(f"Fuel: {self.fuel}")
        print(f"Gold: {self.gold}")
        print(f"Oxygen: {self.oxygen}/100")
        print(f"Level: {self.level}")
        print(f"XP: {self.xp}")
        print(f"Items: {', '.join(self.items) if self.items else 'None'}")
        print("="*50)
    
    def level_up(self):
        """Level up if enough XP."""
        if self.xp >= 100:
            self.level += 1
            self.xp = 0
            self.health = min(100, self.health + 20)
            print(f"🎉 LEVEL UP! You are now level {self.level}!")
            print(f"❤️  Health restored to {self.health}")
            return True
        return False
    
    def use_oxygen(self):
        """Use oxygen supply."""
        if self.oxygen < 10:
            print("⚠️  Not enough oxygen! Minimum 10 required.")
            return False
        
        self.oxygen = min(100, self.oxygen + 20)
        print(f"💨 Oxygen replenished to {self.oxygen}")
        return True
    
    def collect_gold(self, amount):
        """Collect gold."""
        self.gold += amount
        print(f"💰 Collected {amount} gold! Total: {self.gold}")


class Alien:
    """Alien enemy in the space game."""
    
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
    
    def attack_player(self, player):
        """
        Alien attacks the player.
        
        Args:
            player: Player object to attack
            
        Returns:
            int: Damage dealt
        """
        damage = random.randint(3, self.attack)
        player.health -= damage
        
        print(f"👽 {self.name} attacks you for {damage} damage!")
        
        if player.health <= 0:
            print(f"💀 {self.name} has defeated you!")
        
        return damage


class SpaceGame:
    """Main space exploration game."""
    
    def __init__(self):
        self.player = Player()
    
    def create_alien(self):
        """Creates a random alien enemy."""
        aliens = [
            Alien("Martian", 30, 5),
            Alien("Venusian", 50, 8),
            Alien("Zorgon", 100, 15),
            Alien("Cybertronian", 40, 6),
            Alien("Void Entity", 70, 10)
        ]
        return random.choice(aliens)
    
    def combat(self, alien):
        """
        Combat loop: Player and alien take turns attacking until one is defeated.
        
        Args:
            alien: Alien object to fight
            
        Returns:
            bool: True if player wins, False if player loses or flees
        """
        print("\n" + "="*60)
        print(f"⚔️  COMBAT STARTED: {alien.name} appears!")
        print(f"👽 Alien Health: {alien.health}/{alien.max_health}")
        print(f"❤️  Your Health: {self.player.health}/100")
        print("="*60)
        
        round_num = 1
        while self.player.health > 0 and alien.health > 0:
            print(f"\n--- Round {round_num} ---")
            print(f"Your Health: {self.player.health} | Alien Health: {alien.health}")
            
            # Player's turn
            print("\nYour turn:")
            print("1. Attack")
            print("2. Use Item")
            print("3. Flee")
            
            choice = input("Choose action (1-3): ").strip()
            
            if choice == "1":
                damage = self.attack_alien(alien)
                print(f"⚔️  You deal {damage} damage to {alien.name}!")
                
                if alien.health <= 0:
                    print(f"\n🎉 VICTORY! You defeated {alien.name}!")
                    self.loot_alien(alien)
                    self.player.xp += 50
                    self.player.level_up()
                    return True
                    
            elif choice == "2":
                if self.player.items:
                    print(f"Using {self.player.items[0]}...")
                else:
                    print("No items to use!")
                    continue
                    
            elif choice == "3":
                flee_chance = random.random()
                if flee_chance > 0.5:
                    print("🏃 You successfully fled from combat!")
                    return False
                else:
                    print("❌ Failed to flee!")
            else:
                print("Invalid choice!")
                continue
            
            # Alien's turn
            if alien.health > 0:
                print(f"\n{alien.name}'s turn:")
                time.sleep(1)
                alien.attack_player(self.player)
                
                if self.player.health <= 0:
                    print(f"\n💀 DEFEAT! {alien.name} has killed you!")
                    print("🎮 Game Over!")
                    return False
            
            round_num += 1
        
        return False
    
    def attack_alien(self, alien):
        """
        Player attacks the alien.
        
        Args:
            alien: Alien object to attack
            
        Returns:
            int: Damage dealt
        """
        damage = random.randint(5, 15)
        damage += (self.player.level - 1) * 2
        alien.health -= damage
        
        print(f"⚔️  You attack {alien.name} for {damage} damage!")
        
        return damage
    
    def loot_alien(self, alien):
        """
        Loot gold from defeated alien.
        
        Args:
            alien: Defeated alien object
        """
        gold_looted = random.randint(10, 50)
        difficulty_bonus = alien.max_health // 10
        gold_looted += difficulty_bonus
        
        self.player.collect_gold(gold_looted)
        
        if random.random() > 0.7:
            items = ["Health Potion", "Oxygen Tank", "Shield Booster", "Laser Upgrade"]
            item = random.choice(items)
            self.player.items.append(item)
            print(f"🎁 Found item: {item}!")
    
    def alien_encounter(self):
        """Handle alien encounter event."""
        print("\n👽 An alien ship approaches!")
        alien = self.create_alien()
        print(f"A wild {alien.name} appears!")
        
        self.combat(alien)


# Test
if __name__ == "__main__":
    print("🚀 SPACE COMBAT TEST 🚀")
    print("="*60)
    
    game = SpaceGame()
    
    test_alien = Alien("Test Zorgon", 50, 8)
    
    print(f"\nTest Alien: {test_alien.name}")
    print(f"Health: {test_alien.health}")
    print(f"Attack: {test_alien.attack}")
    
    result = game.combat(test_alien)
    
    print(f"\nCombat Result: {'VICTORY' if result else 'DEFEAT/FLEE'}")
    print(f"Final Player Health: {game.player.health}")
    print(f"Final Gold: {game.player.gold}")
