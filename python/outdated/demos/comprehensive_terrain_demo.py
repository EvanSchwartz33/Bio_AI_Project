#!/usr/bin/env python3
"""
Comprehensive demonstration of terrain barriers in bio-inspired infrastructure optimization
"""

import os
import sys
import json

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.map_generation.aerial_map_generator import AerialMapGenerator  
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper

def run_comprehensive_demo():
    """Run comprehensive terrain barriers demonstration"""
    
    print("Bio-Inspired Infrastructure Optimization with Terrain Barriers")
    print("=" * 70)
    
    # Generate multiple maps with different terrain configurations
    print("\n[MAP] Generating maps with terrain barriers...")
    generator = AerialMapGenerator(width=1000, height=800)
    optimizer = MicrobiologicalQwenWrapper(enable_learning=False)
    
    results = []
    
    for i in range(3):
        map_id = f"terrain_demo_{i+1}"
        print(f"\nMap {i+1}: {map_id}")
        
        # Generate map with terrain barriers
        map_data = generator.generate_aerial_map(num_towns=8, map_id=map_id)
        generator.visualize_map_data(map_id)
        
        # Analyze terrain composition
        mountains = [b for b in map_data['terrain_barriers'] if b['type'] == 'mountain']
        rivers = [b for b in map_data['terrain_barriers'] if b['type'] == 'river']
        
        print(f"  Towns: {len(map_data['towns'])}")
        print(f"  Mountains: {len(mountains)} (3x cost)")
        print(f"  Rivers: {len(rivers)} (2x cost)")
        
        # Optimize with terrain awareness
        optimization_result = optimizer.optimize_road_network(map_data)
        routes = optimization_result['optimized_routes']
        
        # Analyze route efficiency
        clear_routes = [r for r in routes if r.get('terrain_cost_multiplier', 1.0) == 1.0]
        river_routes = [r for r in routes if r.get('terrain_cost_multiplier', 1.0) == 2.0]  
        mountain_routes = [r for r in routes if r.get('terrain_cost_multiplier', 1.0) == 3.0]
        
        total_distance = sum(r['distance'] for r in routes)
        total_adjusted_cost = sum(r.get('adjusted_cost', r['distance']) for r in routes)
        terrain_penalty = total_adjusted_cost - total_distance
        
        print(f"  Routes: {len(routes)} total")
        print(f"    - Clear terrain: {len(clear_routes)}")
        print(f"    - Through rivers: {len(river_routes)}")  
        print(f"    - Through mountains: {len(mountain_routes)}")
        print(f"  Cost impact: {terrain_penalty:.1f} units ({terrain_penalty/total_distance*100:.1f}% increase)")
        
        results.append({
            'map_id': map_id,
            'map_data': map_data,
            'optimization_result': optimization_result,
            'analysis': {
                'total_routes': len(routes),
                'clear_routes': len(clear_routes),
                'river_routes': len(river_routes),
                'mountain_routes': len(mountain_routes),
                'total_distance': total_distance,
                'total_adjusted_cost': total_adjusted_cost,
                'terrain_penalty': terrain_penalty,
                'penalty_percentage': terrain_penalty/total_distance*100 if total_distance > 0 else 0
            }
        })
    
    # Generate summary analysis
    print(f"\n[ANALYSIS] Summary Analysis:")
    print("-" * 50)
    
    total_maps = len(results)
    avg_towns = sum(len(r['map_data']['towns']) for r in results) / total_maps
    avg_barriers = sum(len(r['map_data']['terrain_barriers']) for r in results) / total_maps
    avg_penalty = sum(r['analysis']['penalty_percentage'] for r in results) / total_maps
    
    print(f"Maps generated: {total_maps}")
    print(f"Average towns per map: {avg_towns:.1f}")
    print(f"Average terrain barriers per map: {avg_barriers:.1f}")
    print(f"Average terrain cost penalty: {avg_penalty:.1f}%")
    
    # Show microbiological principles in action
    print(f"\n[BIO] Microbiological Principles Applied:")
    print("-" * 50)
    
    principle_examples = {
        'Efficiency': 'Routes avoid high-cost terrain when possible',
        'Redundancy': 'Multiple paths created despite terrain obstacles', 
        'Adaptation': 'Algorithm adjusts to terrain constraints dynamically',
        'Hierarchy': 'Important towns get priority even through difficult terrain',
        'Pruning': 'Inefficient high-cost routes are eliminated'
    }
    
    for principle, description in principle_examples.items():
        print(f"  {principle}: {description}")
    
    # Save comprehensive results
    with open('optimization_results/comprehensive_terrain_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n[SAVE] Results saved to: optimization_results/comprehensive_terrain_results.json")
    print(f"[SAVE] Map images and visualizations saved to: maps/ directory")
    
    print(f"\n[SUCCESS] Comprehensive terrain barriers demonstration completed!")
    print(f"\nKey Features Demonstrated:")
    print(f"  + Mountain generation (3x traversal cost)")
    print(f"  + River generation (2x traversal cost)")  
    print(f"  + Terrain-aware pathfinding algorithms")
    print(f"  + Bio-inspired optimization with terrain costs")
    print(f"  + Visual map generation with barriers")
    print(f"  + Cost-benefit analysis for infrastructure planning")

if __name__ == "__main__":
    run_comprehensive_demo()