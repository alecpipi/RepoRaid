"""
Implementation of level_up() for Player class
"""


class Player:
    """Player character."""
    
    def __init__(self):
        self.health = 100
        self.fuel = 50
        self.gold = 0
        self.items = []
        self.oxygen = 100
        self.xp = 0
        self.level = 1
    
    def level_up(self):
        """
        Level up the player if enough XP is accumulated.
        
        XP required to level up: 100
        Resets XP to 0 after leveling up.
        Restores some health on level up.
        
        Returns:
            bool: True if leveled up, False if not enough XP
        """
        xp_required = 100
        
        if self.xp >= xp_required:
            self.level += 1
            self.xp = 0
            # Restore health on level up
            health_bonus = 20
            self.health = min(100, self.health + health_bonus)
            
            print(f"🎉 LEVEL UP! You are now level {self.level}!")
            print(f"❤️  Health restored by {health_bonus} points!")
            print(f"📊 XP reset to 0")
            
            return True
        else:
            xp_needed = xp_required - self.xp
            print(f"📊 Not enough XP to level up. Need {xp_needed} more XP.")
            return False
    
    def gain_xp(self, amount):
        """Gain XP and check for level up."""
        self.xp += amount
        print(f"⭐ Gained {amount} XP! Total: {self.xp}")
        
        # Auto level up if enough XP
        if self.xp >= 100:
            return self.level_up()
        return False


# Test
if __name__ == "__main__":
    player = Player()
    
    print("=== Test 1: Not enough XP ===")
    player.level_up()
    
    print("\n=== Test 2: Gain XP and Level Up ===")
    player.gain_xp(50)
    player.gain_xp(60)  # Should trigger level up
    
    print(f"\nFinal Level: {player.level}")
    print(f"Final XP: {player.xp}")
    print(f"Final Health: {player.health}")
