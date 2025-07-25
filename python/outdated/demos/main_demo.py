#!/usr/bin/env python3
"""
Main Demo Script - Complete Bio-Inspired Infrastructure Optimization Pipeline
Demonstrates the full system: map generation, encoding, AI optimization, and visual overlays
"""

import os
import sys
from typing import List, Dict, Any

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import all components
from src.map_generation.aerial_map_generator import AerialMapGenerator
from src.map_generation.map_encoder import MapEncoder
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
from src.bio_optimization.road_overlay_optimizer import RoadOverlayOptimizer

def main():
    """
    Complete demonstration of the bio-inspired infrastructure optimization system
    """
    
    print("=" * 60)
    print("BIO-INSPIRED INFRASTRUCTURE OPTIMIZATION SYSTEM")
    print("Using Physarum polycephalum (slime mold) algorithms")
    print("=" * 60)
    
    # Step 1: Check API configuration
    print("\n1. CHECKING API CONFIGURATION")
    print("-" * 30)
    
    api_key = os.getenv('QWEN_API_KEY')
    if not api_key:
        print("WARNING: No QWEN_API_KEY found in environment")
        print("   Create a .env file with: QWEN_API_KEY=your_api_key")
        print("   The system will use fallback algorithms without AI analysis")
        use_ai = False
    else:
        print("SUCCESS: QWEN_API_KEY found")
        try:
            wrapper = MicrobiologicalQwenWrapper(api_key)
            if wrapper.test_connection():
                print("SUCCESS: AI connection successful")
                use_ai = True
            else:
                print("WARNING: AI connection failed - using fallback algorithms")
                use_ai = False
        except Exception as e:
            print(f"WARNING: AI initialization failed: {e}")
            print("   Using fallback algorithms")
            use_ai = False
    
    # Step 2: Generate aerial maps with towns
    print("\n2. GENERATING AERIAL MAPS WITH TOWNS")
    print("-" * 40)
    
    generator = AerialMapGenerator()
    
    # Generate a batch of maps for demonstration
    print("Generating 3 demo maps...")
    demo_maps = []
    
    for i in range(3):
        num_towns = 6 + i * 2  # 6, 8, 10 towns
        map_id = f"demo_map_{i+1:02d}"
        
        print(f"  Creating map {i+1}: {map_id} with {num_towns} towns")
        map_data = generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
        demo_maps.append(map_data)
    
    print(f"SUCCESS: Generated {len(demo_maps)} aerial maps")
    
    # Step 3: Encode maps for AI processing
    print("\n3. ENCODING MAPS FOR AI PROCESSING")
    print("-" * 38)
    
    encoder = MapEncoder()
    encoded_maps = []
    
    for map_data in demo_maps:
        map_id = map_data['map_id']
        print(f"  Encoding map: {map_id}")
        
        encoded_data = encoder.encode_map_to_data(map_id)
        encoder.save_encoded_data(map_id, encoded_data)
        encoded_maps.append(encoded_data)
        
        print(f"    Towns: {encoded_data['town_data']['count']}")
        print(f"    Clusters: {len(encoded_data['spatial_relationships']['town_clusters'])}")
    
    print(f"SUCCESS: Encoded {len(encoded_maps)} maps")
    
    # Step 4: Optimize road networks using microbiological algorithms
    print("\n4. OPTIMIZING ROAD NETWORKS")
    print("-" * 30)
    
    if use_ai:
        print("Using AI-powered microbiological optimization...")
        optimizer = RoadOverlayOptimizer(api_key)
    else:
        print("Using computational microbiological algorithms...")
        optimizer = RoadOverlayOptimizer()  # Will use fallback algorithms
    
    optimization_results = []
    
    for map_data in demo_maps:
        map_id = map_data['map_id']
        print(f"  Optimizing: {map_id}")
        
        try:
            result = optimizer.optimize_map_roads(map_id)
            optimization_results.append(result)
            
            summary = result['optimization_summary']
            print(f"    Routes: {summary['total_routes']}")
            print(f"    Total length: {summary['efficiency_metrics']['total_network_length']:.1f}")
            
        except Exception as e:
            print(f"    ERROR: Optimization failed: {e}")
            continue
    
    print(f"SUCCESS: Optimized {len(optimization_results)} maps")
    
    # Step 5: Generate comparison visualizations
    print("\n5. GENERATING COMPARISON VISUALIZATIONS")
    print("-" * 42)
    
    for result in optimization_results:
        map_id = result['map_id']
        print(f"  Creating comparison for: {map_id}")
        
        try:
            comparison_path = optimizer.visualize_optimization_comparison(map_id)
            print(f"    Saved: {comparison_path}")
        except Exception as e:
            print(f"    ERROR: Comparison failed: {e}")
    
    # Step 6: Display comprehensive results
    print("\n6. OPTIMIZATION RESULTS SUMMARY")
    print("-" * 34)
    
    if optimization_results:
        total_maps = len(optimization_results)
        total_routes = sum(r['optimization_summary']['total_routes'] for r in optimization_results)
        total_length = sum(r['optimization_summary']['efficiency_metrics']['total_network_length'] 
                          for r in optimization_results)
        
        print(f"Total maps optimized: {total_maps}")
        print(f"Total routes generated: {total_routes}")
        print(f"Total road network length: {total_length:.1f}")
        print(f"Average routes per map: {total_routes/total_maps:.1f}")
        print(f"Average network length: {total_length/total_maps:.1f}")
        
        print("\nMicrobiological principles applied:")
        if optimization_results:
            principles = optimization_results[0]['ai_optimization'].get('microbiological_principles_applied', {})
            for key, value in principles.items():
                print(f"  - {key.title()}: {value}")
        
        print(f"\nOutput files saved in:")
        print(f"  Maps: maps/")
        print(f"  Data: generated_maps/")
        print(f"  Optimized: optimized_maps/")
        
    else:
        print("ERROR: No maps were successfully optimized")
    
    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    
    if use_ai:
        print("AI: Used AI-powered microbiological optimization")
    else:
        print("COMPUTATIONAL: Used computational microbiological algorithms")
    
    print("FILES: Check output folders for generated maps and optimizations")
    print("=" * 60)

def quick_demo():
    """
    Quick demonstration with a single map
    """
    
    print("QUICK DEMO - Single Map Optimization")
    print("=" * 40)
    
    # Generate one map
    generator = AerialMapGenerator()
    map_data = generator.generate_aerial_map(num_towns=8, map_id="quick_demo")
    
    # Optimize it
    try:
        optimizer = RoadOverlayOptimizer()
        result = optimizer.optimize_map_roads("quick_demo")
        
        print(f"Optimized map with {result['optimization_summary']['total_routes']} routes")
        print(f"Overlay saved: {result['visual_overlay']['overlay_path']}")
        
        # Create comparison
        comparison = optimizer.visualize_optimization_comparison("quick_demo")
        print(f"Comparison saved: {comparison}")
        
    except Exception as e:
        print(f"X Quick demo failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        quick_demo()
    else:
        main()