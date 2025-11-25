#!/usr/bin/env python3
"""
EcoVision AI - Enhanced Environmental Impact Scanner
With real image processing capability
"""

import os
import time
from enhanced_model import EnhancedEcoModel
from impact_calculator import ImpactCalculator

def clear_screen():
    os.system('clear')

def display_header():
    print("=" * 60)
    print("🌱         ECOVISION AI - ENHANCED SCANNER         🌱")
    print("=" * 60)

def display_impact(impact):
    """Display environmental impact in a nice format"""
    print(f"\n🌍 ENVIRONMENTAL IMPACT for {impact['item_name']}:")
    print("📊" + "─" * 40)
    print(f"📉 CO2 Reduction:    {impact['co2_saved_kg']:.3f} kg")
    print(f"💧 Water Saved:      {impact['water_saved_liters']:.1f} liters") 
    print(f"🗑️  Waste Reduced:    {impact['waste_reduced_kg']:.1f} kg")
    print("♻️ " + "─" * 40)
    print(f"Recyclable: {'✅ Yes' if impact['recyclable'] else '❌ No'}")
    print(f"💡 Tip: {impact['disposal_tip']}")
    
    if impact['alternatives']:
        print("\n🔄 ECO-FRIENDLY ALTERNATIVES:")
        for alt in impact['alternatives']:
            print(f"   • {alt}")

def main():
    clear_screen()
    display_header()
    print("🚀 Initializing Enhanced EcoVision AI...")
    
    # Ensure directories exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    
    try:
        # Initialize components
        print("🔄 Loading Enhanced AI Model...")
        model = EnhancedEcoModel()
        
        print("🔄 Loading Impact Calculator...")
        calculator = ImpactCalculator()
        
        print("✅ Enhanced EcoVision AI Ready!")
        time.sleep(1)
        
        # Main application loop
        while True:
            clear_screen()
            display_header()
            print(f"\n📱 MAIN MENU - Scans: {calculator.user_stats['total_scans']}")
            print("1. 📸 Scan Object from Image")
            print("2. ⌨️  Describe Object (Text Analysis)")
            print("3. 📊 View Environmental Impact")
            print("4. 🏆 Achievements & Progress")
            print("5. 📋 Item Database")
            print("6. 🎯 Quick Scan (Popular Items)")
            print("7. 🚪 Exit")
            
            choice = input("\n🎯 Choose an option (1-7): ").strip()
            
            if choice == '1':
                # Image scanning
                clear_screen()
                display_header()
                print("\n📸 IMAGE SCANNING")
                print("\n💡 Save your photo in EcoVisionAI folder first")
                filename = input("Enter image filename (or press Enter for demo): ").strip()
                
                if not filename:
                    filename = "scan.jpg"
                    print("Using demo scan...")
                
                result = model.predict_from_image(filename)
                
                if "error" in result:
                    print(f"❌ {result['error']}")
                else:
                    print(f"\n✅ AI Detection Complete!")
                    print(f"📦 Identified: {result['label']}")
                    print(f"🎯 Confidence: {result['confidence']:.0%}")
                    print(f"🔧 Method: {result['method']}")
                    
                    impact = calculator.calculate_impact(result['label'])
                    if impact:
                        display_impact(impact)
                        calculator.record_scan(result['label'], impact)
                        print(f"\n💾 Scan recorded! Total: {calculator.user_stats['total_scans']}")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '2':
                # Text description
                clear_screen()
                display_header()
                print("\n⌨️  TEXT DESCRIPTION ANALYSIS")
                description = input("\nDescribe the item (e.g., 'plastic water bottle'): ").strip()
                
                if description:
                    result = model.predict_from_text(description)
                    print(f"\n✅ Analysis Complete!")
                    print(f"📦 Identified: {result['label']}")
                    print(f"🎯 Confidence: {result['confidence']:.0%}")
                    
                    impact = calculator.calculate_impact(result['label'])
                    if impact:
                        display_impact(impact)
                        calculator.record_scan(result['label'], impact)
                else:
                    print("❌ Please enter a description")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '3':
                # View impact
                clear_screen()
                display_header()
                print("\n📊 ENVIRONMENTAL IMPACT DASHBOARD")
                
                stats = calculator.user_stats
                print(f"\n📈 SCAN STATISTICS:")
                print(f"   Total Scans: {stats['total_scans']}")
                print(f"   CO2 Saved: {stats['total_co2_saved_kg']:.3f} kg")
                print(f"   Water Saved: {stats['total_water_saved_liters']:.1f} liters")
                print(f"   Waste Reduced: {stats['total_waste_reduced_kg']:.1f} kg")
                
                if stats['total_co2_saved_kg'] > 0:
                    print(f"\n🌎 ENVIRONMENTAL EQUIVALENTS:")
                    trees = stats['total_co2_saved_kg'] / 21.77
                    miles = stats['total_co2_saved_kg'] / 0.404
                    showers = stats['total_water_saved_liters'] / 65  # avg shower
                    
                    print(f"   🌳 {trees:.1f} trees planted for one year")
                    print(f"   🚗 {miles:.1f} car miles not driven") 
                    print(f"   🚿 {showers:.1f} showers saved")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '4':
                # Achievements
                clear_screen()
                display_header()
                print("\n🏆 ACHIEVEMENTS & PROGRESS")
                
                achievements = calculator.user_stats.get('achievements', [])
                stats = calculator.user_stats
                
                if achievements:
                    print("\n✅ UNLOCKED ACHIEVEMENTS:")
                    for achievement in achievements:
                        print(f"   • {achievement}")
                else:
                    print("\n💪 Keep scanning to unlock achievements!")
                
                # Progress to next achievements
                print(f"\n📊 PROGRESS:")
                print(f"   Scans: {stats['total_scans']}/15 for next level")
                print(f"   CO2 Saved: {stats['total_co2_saved_kg']:.1f}/2.0 kg for next achievement")
                print(f"   Water Saved: {stats['total_water_saved_liters']:.0f}/50 liters for next achievement")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '5':
                # Database
                clear_screen()
                display_header()
                print("\n📋 ENVIRONMENTAL ITEM DATABASE")
                
                items = list(calculator.impact_data.keys())
                print(f"\n📦 Tracking {len(items)} items:")
                
                for i, item_id in enumerate(items, 1):
                    item_data = calculator.impact_data[item_id]
                    print(f"\n{i}. {item_data['name']}")
                    print(f"   CO2: {item_data['co2_kg']} kg | Water: {item_data['water_liters']} L")
                    print(f"   Waste: {item_data['waste_kg']} kg | Recyclable: {'Yes' if item_data['recyclable'] else 'No'}")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '6':
                # Quick scan
                clear_screen()
                display_header()
                print("\n🎯 QUICK SCAN - POPULAR ITEMS")
                
                popular_items = ["plastic_bottle", "paper_cup", "aluminum_can", "glass_bottle"]
                print("\nQuick scan items:")
                for i, item_id in enumerate(popular_items, 1):
                    item_name = calculator.impact_data[item_id]['name']
                    print(f"{i}. {item_name}")
                
                try:
                    quick_choice = int(input(f"\nSelect item (1-{len(popular_items)}): "))
                    if 1 <= quick_choice <= len(popular_items):
                        selected_item = popular_items[quick_choice-1]
                        impact = calculator.calculate_impact(selected_item)
                        
                        if impact:
                            display_impact(impact)
                            calculator.record_scan(selected_item, impact)
                            print(f"\n✅ Quick scan recorded!")
                    else:
                        print("❌ Invalid selection!")
                except ValueError:
                    print("❌ Please enter a valid number!")
                
                input("\n⏎ Press Enter to continue...")
                
            elif choice == '7':
                print("\n🙏 Thank you for using EcoVision AI! 🌍")
                print("💚 Together we're making a difference!")
                break
            else:
                print("❌ Invalid choice! Please select 1-7")
                time.sleep(1)
                
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
