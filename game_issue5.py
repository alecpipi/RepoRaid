"""
Implementation of attack_player() for Issue #5 - $1000 bounty
Alien Attack System
"""

import random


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
    
    def take_damage(self, damage):
        """Apply damage to player."""
        self.health -= damage
        if self.health < 0:
            self.health = 0


class Alien:
    """Alien enemy in the space game."""
    
    def __init__(self, name, health, attack):
        """
        Initialize Alien.
        
        Args:
            name: Alien name
            health: Health points (30-100 typical)
            attack: Max attack power (5-15 typical)
        """
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
    
    def attack_player(self, player):
        """
        Alien attacks the player with randomized damage.
        
        Args:
            player: Player object to attack
            
        Returns:
            int: Actual damage dealt to player
            
        Note:
            Damage varies between 3 and alien's max attack power
            This creates unpredictable combat scenarios
            
        Example:
            >>> alien = Alien("Zorgon", 100, 15)
            >>> player = Player()
            >>> damage = alien.attack_player(player)
            >>> print(f"Zorgon dealt {damage} damage!")
            >>> print(f"Player health: {player.health}")
        """
        # Calculate random damage between 3 and max attack power
        min_damage = 3
        max_damage = self.attack
        
        damage = random.randint(min_damage, max_damage)
        
        # Apply damage to player
        player.take_damage(damage)
        
        # Display attack message
        print(f"👽 {self.name} attacks you for {damage} damage!")
        
        # Check if player is defeated
        if player.health <= 0:
            print(f"💀 {self.name} has defeated you!")
            print("🎮 Game Over!")
        else:
            print(f"❤️  Your health: {player.health}/100")
        
        return damage
    
    def is_alive(self):
        """Check if alien is still alive."""
        return self.health > 0
    
    def __str__(self):
        """String representation of alien."""
        return f"{self.name} (HP: {self.health}/{self.max_health}, ATK: {self.attack})"


# Test
if __name__ == "__main__":
    print("🚀 ALIEN ATTACK TEST 🚀")
    print("="*60)
    
    # Test 1: Basic attack
    print("\n--- Test 1: Basic Attack ---")
    player = Player()
    alien = Alien("Test Martian", 50, 8)
    
    print(f"Alien: {alien}")
    print(f"Player Health: {player.health}/100")
    
    damage = alien.attack_player(player)
    print(f"Damage dealt: {damage}")
    print(f"Expected range: 3-{alien.attack}")
    
    # Test 2: Multiple attacks
    print("\n--- Test 2: Multiple Attacks ---")
    player2 = Player()
    alien2 = Alien("Zorgon", 100, 15)
    
    print(f"Alien: {alien2}")
    
    for i in range(5):
        if player2.health > 0:
            print(f"\nAttack #{i+1}:")
            damage = alien2.attack_player(player2)
            if player2.health <= 0:
                break
    
    # Test 3: Different alien types
    print("\n--- Test 3: Different Alien Types ---")
    aliens = [
        Alien("Martian", 30, 5),
        Alien("Venusian", 50, 8),
        Alien("Zorgon", 100, 15),
        Alien("Cybertronian", 40, 6),
        Alien("Void Entity", 70, 10)
    ]
    
    for alien in aliens:
        test_player = Player()
        print(f"\n{alien.name} attacks:")
        damage = alien.attack_player(test_player)
        print(f"  Damage: {damage} (range: 3-{alien.attack})")
    
    print("\n" + "="*60)
    print("✅ All tests completed!")
