#!/usr/bin/env python3
"""
Batch Optimization Script
Optimizes the 50 generated maps using AI and collects training data
"""

from road_overlay_optimizer import RoadOverlayOptimizer
from aerial_map_generator import AerialMapGenerator
import time
import random

def optimize_all_maps():
    """Optimize all generated training maps"""
    
    print("OPTIMIZING ALL TRAINING MAPS")
    print("=" * 35)
    
    # Get all available maps
    generator = AerialMapGenerator()
    all_maps = generator.get_all_maps()
    
    # Filter for training maps
    training_maps = [m for m in all_maps if m.startswith('training_map_')]
    training_maps.sort()
    
    print(f"Found {len(training_maps)} training maps to optimize")
    
    # Initialize optimizer
    optimizer = RoadOverlayOptimizer()
    
    # Track results
    successful_optimizations = 0
    failed_optimizations = 0
    total_routes = 0
    
    for i, map_id in enumerate(training_maps, 1):
        print(f"Optimizing {i}/{len(training_maps)}: {map_id}")
        
        try:
            # Optimize the map
            result = optimizer.optimize_map_roads(map_id)
            
            # Track statistics
            routes_count = result['optimization_summary']['total_routes']
            total_routes += routes_count
            successful_optimizations += 1
            
            print(f"  Success: {routes_count} routes")
            
            # Small delay to avoid overwhelming the API
            time.sleep(1)
            
        except Exception as e:
            failed_optimizations += 1
            print(f"  Failed: {str(e)[:100]}")
            continue
        
        # Progress update every 10 maps
        if i % 10 == 0:
            print(f"\nProgress: {i}/{len(training_maps)} maps")
            print(f"Success: {successful_optimizations}, Failed: {failed_optimizations}")
            print(f"Routes generated: {total_routes}")
            print()
    
    # Final summary
    print("\n" + "=" * 35)
    print("BATCH OPTIMIZATION COMPLETE")
    print(f"Maps processed: {len(training_maps)}")
    print(f"Successful: {successful_optimizations}")
    print(f"Failed: {failed_optimizations}")
    print(f"Success rate: {100*successful_optimizations/len(training_maps):.1f}%")
    print(f"Total routes optimized: {total_routes}")
    if successful_optimizations > 0:
        print(f"Average routes per map: {total_routes/successful_optimizations:.1f}")

def optimize_sample_maps(count=10):
    """Optimize a sample of maps for testing"""
    
    print(f"OPTIMIZING SAMPLE OF {count} MAPS")
    print("=" * 30)
    
    # Get all training maps
    generator = AerialMapGenerator()
    all_maps = generator.get_all_maps()
    training_maps = [m for m in all_maps if m.startswith('training_map_')]
    
    # Select random sample
    sample_maps = random.sample(training_maps, min(count, len(training_maps)))
    sample_maps.sort()
    
    print(f"Selected {len(sample_maps)} maps: {', '.join(sample_maps)}")
    
    optimizer = RoadOverlayOptimizer()
    
    for i, map_id in enumerate(sample_maps, 1):
        print(f"\nOptimizing {i}/{len(sample_maps)}: {map_id}")
        
        try:
            result = optimizer.optimize_map_roads(map_id)
            routes_count = result['optimization_summary']['total_routes']
            print(f"  Generated {routes_count} routes")
            
            # Show some optimization details
            method = result['ai_optimization']['optimization_method']
            print(f"  Method: {method}")
            
        except Exception as e:
            print(f"  Failed: {e}")
        
        time.sleep(0.5)
    
    print(f"\nSample optimization complete!")

def add_sample_feedback():
    """Add sample feedback to recent optimizations for learning"""
    
    print("ADDING SAMPLE FEEDBACK")
    print("=" * 25)
    
    from qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
    
    wrapper = MicrobiologicalQwenWrapper(enable_learning=True)
    insights = wrapper.get_learning_insights()
    
    print(f"Current training sessions: {insights['total_sessions']}")
    print(f"Sessions with feedback: {insights['rated_sessions']}")
    
    # Sample feedback patterns
    feedback_patterns = [
        (8.5, "Excellent connectivity and efficiency"),
        (7.2, "Good routes but could use more redundancy"),
        (9.0, "Perfect balance of all factors"),
        (6.8, "Adequate but some routes seem inefficient"),
        (8.9, "Very good optimization, minor improvements possible"),
        (7.5, "Solid performance overall"),
        (8.2, "Good route selection and clustering"),
        (7.8, "Nice network topology"),
        (8.7, "Excellent use of microbiological principles"),
        (9.2, "Outstanding optimization quality")
    ]
    
    # Note: In a real scenario, you would get the actual session IDs
    # from recent optimizations and add real user feedback
    print("Sample feedback patterns ready for use:")
    for rating, comment in feedback_patterns:
        print(f"  {rating}/10: {comment}")
    
    print("Use wrapper.add_feedback(session_id, rating, comment) after optimizations")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--sample":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            optimize_sample_maps(count)
        elif sys.argv[1] == "--feedback":
            add_sample_feedback()
    else:
        optimize_all_maps()