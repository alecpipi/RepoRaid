"""
Implementation of check_status() for Player class
Quick implementation for bounty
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
    
    def check_status(self):
        """
        Displays current player status.
        
        Shows all player stats including health, fuel, gold, items,
        oxygen, level, and XP in a formatted display.
        
        Returns:
            dict: Player status information
        """
        status = {
            "health": self.health,
            "fuel": self.fuel,
            "gold": self.gold,
            "items": self.items,
            "oxygen": self.oxygen,
            "level": self.level,
            "xp": self.xp
        }
        
        # Display formatted status
        print("\n" + "="*50)
        print(f"{'PLAYER STATUS':^50}")
        print("="*50)
        print(f"❤️  Health: {self.health}/100")
        print(f"⛽ Fuel: {self.fuel}")
        print(f"💰 Gold: {self.gold}")
        print(f"💨 Oxygen: {self.oxygen}/100")
        print(f"⭐ Level: {self.level}")
        print(f"📊 XP: {self.xp}/100")
        print(f"🎒 Items: {', '.join(self.items) if self.items else 'None'}")
        print("="*50)
        
        return status


# Test
if __name__ == "__main__":
    player = Player()
    player.items = ["Health Potion", "Laser Sword"]
    player.gold = 150
    player.xp = 75
    
    status = player.check_status()
    print(f"\nReturned: {status}")
