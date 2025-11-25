import json
import os
from datetime import datetime

class ImpactCalculator:
    def __init__(self, config_path="config.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        self.impact_data = self.load_impact_data()
        self.user_stats = self.load_user_stats()
    
    def load_impact_data(self):
        """Load environmental impact database"""
        try:
            data_path = self.config['impact_data_path']
            with open(data_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading impact data: {e}")
            return {}
    
    def load_user_stats(self):
        """Load or create user statistics"""
        stats_path = self.config['user_data_path']
        if os.path.exists(stats_path):
            try:
                with open(stats_path, 'r') as f:
                    return json.load(f)
            except:
                pass
        
        # Create new user stats
        default_stats = {
            "total_scans": 0,
            "total_co2_saved_kg": 0,
            "total_water_saved_liters": 0,
            "total_waste_reduced_kg": 0,
            "scan_history": [],
            "achievements": [],
            "favorite_alternatives": []
        }
        self.save_user_stats(default_stats)
        return default_stats
    
    def save_user_stats(self, stats=None):
        """Save user statistics to file"""
        if stats is None:
            stats = self.user_stats
        try:
            os.makedirs(os.path.dirname(self.config['user_data_path']), exist_ok=True)
            with open(self.config['user_data_path'], 'w') as f:
                json.dump(stats, f, indent=2)
        except Exception as e:
            print(f"Error saving user stats: {e}")
    
    def calculate_impact(self, item_id, quantity=1):
        """Calculate environmental impact for an item"""
        item_data = self.impact_data.get(item_id)
        if not item_data:
            return None
        
        return {
            'item_name': item_data.get('name', item_id),
            'co2_saved_kg': item_data.get('co2_kg', 0) * quantity,
            'water_saved_liters': item_data.get('water_liters', 0) * quantity,
            'waste_reduced_kg': item_data.get('waste_kg', 0) * quantity,
            'alternatives': item_data.get('alternatives', []),
            'recyclable': item_data.get('recyclable', False),
            'disposal_tip': item_data.get('disposal_tip', '')
        }
    
    def record_scan(self, item_id, impact_result):
        """Record a scan and update user statistics"""
        self.user_stats["total_scans"] += 1
        self.user_stats["total_co2_saved_kg"] += impact_result['co2_saved_kg']
        self.user_stats["total_water_saved_liters"] += impact_result['water_saved_liters']
        self.user_stats["total_waste_reduced_kg"] += impact_result['waste_reduced_kg']
        
        # Add to scan history
        scan_record = {
            "timestamp": datetime.now().isoformat(),
            "item": item_id,
            "impact": impact_result
        }
        self.user_stats["scan_history"].append(scan_record)
        
        # Keep only last 50 scans
        if len(self.user_stats["scan_history"]) > 50:
            self.user_stats["scan_history"] = self.user_stats["scan_history"][-50:]
        
        # Check for achievements
        self.check_achievements()
        
        # Save updated stats
        self.save_user_stats()
    
    def check_achievements(self):
        """Check and unlock achievements"""
        achievements = []
        stats = self.user_stats
        
        if stats["total_scans"] >= 5:
            achievements.append("🌱 Eco Beginner")
        if stats["total_scans"] >= 15:
            achievements.append("♻️ Recycling Pro")
        if stats["total_co2_saved_kg"] >= 2:
            achievements.append("🌍 Carbon Hero")
        if stats["total_water_saved_liters"] >= 50:
            achievements.append("💧 Water Guardian")
        if stats["total_waste_reduced_kg"] >= 5:
            achievements.append("🗑️ Waste Warrior")
        
        # Add new achievements
        for achievement in achievements:
            if achievement not in stats["achievements"]:
                stats["achievements"].append(achievement)
                print(f"🎉 Achievement Unlocked: {achievement}!")

if __name__ == "__main__":
    calculator = ImpactCalculator()
    print("✅ Enhanced Calculator ready!")
    print(f"📊 Tracking {len(calculator.impact_data)} environmental items")
