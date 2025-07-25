#!/usr/bin/env python3
"""
Quick Map Generation - Just creates the maps without AI optimization
"""

from aerial_map_generator import AerialMapGenerator
import random

def generate_50_maps_fast():
    """Generate 50 maps quickly without optimization"""
    
    print("GENERATING 50 MAPS QUICKLY")
    print("=" * 30)
    
    generator = AerialMapGenerator()
    generated_maps = []
    
    for i in range(50):
        map_number = i + 1
        
        # Vary town count: 4-15 towns
        if i < 15:
            town_count = random.randint(4, 7)  # Simple
        elif i < 35:
            town_count = random.randint(6, 11)  # Medium
        else:
            town_count = random.randint(10, 15)  # Complex
        
        map_id = f"training_map_{map_number:03d}"
        
        print(f"Map {map_number}/50: {map_id} ({town_count} towns)")
        
        try:
            map_data = generator.generate_aerial_map(num_towns=town_count, map_id=map_id)
            generated_maps.append(map_data)
            
        except Exception as e:
            print(f"  Failed: {e}")
            continue
    
    print(f"\nGenerated {len(generated_maps)} maps successfully")
    
    # Show distribution
    small_maps = len([m for m in generated_maps if m['num_towns'] <= 6])
    medium_maps = len([m for m in generated_maps if 7 <= m['num_towns'] <= 10])
    large_maps = len([m for m in generated_maps if m['num_towns'] >= 11])
    
    print(f"Small maps (4-6 towns): {small_maps}")
    print(f"Medium maps (7-10 towns): {medium_maps}")  
    print(f"Large maps (11+ towns): {large_maps}")
    
    return generated_maps

if __name__ == "__main__":
    maps = generate_50_maps_fast()
    print(f"\nMap generation complete: {len(maps)} maps ready for optimization")