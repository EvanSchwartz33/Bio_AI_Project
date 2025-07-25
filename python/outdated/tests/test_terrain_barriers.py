#!/usr/bin/env python3
"""
Test script for terrain barriers (mountains and rivers) in map generation and AI optimization
"""

import os
import sys
import json

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.map_generation.aerial_map_generator import AerialMapGenerator
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper

def test_terrain_barriers():
    """Test the enhanced map generation and optimization with terrain barriers"""
    
    print("Testing Terrain Barriers Implementation")
    print("=" * 50)
    
    # Generate a map with terrain barriers
    print("\n1. Generating map with terrain barriers...")
    generator = AerialMapGenerator(width=800, height=600)
    map_data = generator.generate_aerial_map(num_towns=6, map_id="terrain_test")
    
    # Display map information
    print(f"Map generated: {map_data['image_path']}")
    print(f"Towns: {len(map_data['towns'])}")
    print(f"Terrain barriers: {len(map_data['terrain_barriers'])}")
    
    # Show terrain details
    for barrier in map_data['terrain_barriers']:
        if barrier['type'] == 'mountain':
            print(f"Mountain {barrier['id']}: center({barrier['center']['x']},{barrier['center']['y']}) "
                  f"radius={barrier['base_radius']} cost={barrier['cost_multiplier']}x")
        elif barrier['type'] == 'river':
            print(f"River {barrier['id']}: {len(barrier['waypoints'])} waypoints "
                  f"width={barrier['width']} cost={barrier['cost_multiplier']}x")
    
    # Create visualization
    print("\n2. Creating visualization...")
    generator.visualize_map_data("terrain_test")
    
    # Test AI optimization with terrain barriers
    print("\n3. Testing AI optimization with terrain awareness...")
    optimizer = MicrobiologicalQwenWrapper(enable_learning=False)
    
    # Optimize road network considering terrain barriers
    result = optimizer.optimize_road_network(map_data)
    
    print(f"Optimization method: {result['optimization_method']}")
    print(f"Routes generated: {len(result['optimized_routes'])}")
    
    # Display route information with terrain costs
    print("\n4. Route Analysis:")
    for i, route in enumerate(result['optimized_routes']):
        terrain_cost = route.get('terrain_cost_multiplier', 1.0)
        adjusted_cost = route.get('adjusted_cost', route['distance'])
        
        print(f"Route {i+1}: {route['type']} - {route['road_class']} "
              f"({route['distance']:.1f} units, terrain cost: {terrain_cost:.1f}x, "
              f"adjusted: {adjusted_cost:.1f})")
    
    # Summary statistics
    total_routes = len(result['optimized_routes'])
    terrain_affected = sum(1 for r in result['optimized_routes'] 
                          if r.get('terrain_cost_multiplier', 1.0) > 1.0)
    
    print(f"\nSummary:")
    print(f"- Total routes: {total_routes}")
    print(f"- Terrain-affected routes: {terrain_affected}")
    print(f"- Clear terrain routes: {total_routes - terrain_affected}")
    
    # Save detailed results
    detailed_results = {
        'map_data': map_data,
        'optimization_result': result,
        'terrain_impact_analysis': {
            'total_routes': total_routes,
            'terrain_affected_routes': terrain_affected,
            'clear_terrain_routes': total_routes - terrain_affected
        }
    }
    
    with open('optimization_results/terrain_test_results.json', 'w') as f:
        json.dump(detailed_results, f, indent=2)
    
    print(f"\nDetailed results saved to: optimization_results/terrain_test_results.json")
    print("\nTest completed successfully!")

if __name__ == "__main__":
    test_terrain_barriers()