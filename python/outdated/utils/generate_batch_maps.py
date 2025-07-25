#!/usr/bin/env python3
"""
Batch Map Generation Script
Generates 50 maps with varying town counts for comprehensive training data
"""

import time
from aerial_map_generator import AerialMapGenerator
from map_encoder import MapEncoder
from qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
from road_overlay_optimizer import RoadOverlayOptimizer

def generate_50_maps():
    """Generate 50 maps with optimization and training data collection"""
    
    print("GENERATING 50 TRAINING MAPS")
    print("=" * 40)
    
    # Initialize components
    generator = AerialMapGenerator()
    encoder = MapEncoder()
    optimizer = RoadOverlayOptimizer()
    
    # Track progress
    successful_maps = 0
    failed_maps = 0
    total_routes = 0
    
    # Generate maps with varying complexity
    for i in range(50):
        map_number = i + 1
        
        # Vary town count: 4-15 towns
        if i < 10:
            town_count = 4 + (i % 4)  # 4-7 towns (simple)
        elif i < 30:
            town_count = 6 + (i % 6)  # 6-11 towns (medium)
        else:
            town_count = 10 + (i % 6)  # 10-15 towns (complex)
        
        map_id = f"batch_map_{map_number:03d}"
        
        print(f"Map {map_number}/50: {map_id} ({town_count} towns)")
        
        try:
            # Generate map
            map_data = generator.generate_aerial_map(num_towns=town_count, map_id=map_id)
            
            # Optimize with AI
            result = optimizer.optimize_map_roads(map_id)
            
            # Track statistics
            routes_generated = len(result['optimization_summary'].get('route_breakdown', {}))
            total_routes += routes_generated
            successful_maps += 1
            
            print(f"  Success: {routes_generated} routes generated")
            
            # Small delay to avoid API rate limits
            time.sleep(0.5)
            
        except Exception as e:
            failed_maps += 1
            print(f"  Failed: {e}")
            continue
        
        # Progress update every 10 maps
        if map_number % 10 == 0:
            print(f"\nProgress: {map_number}/50 maps completed")
            print(f"Success rate: {successful_maps}/{map_number} ({100*successful_maps/map_number:.1f}%)")
            print(f"Total routes generated: {total_routes}")
            print()
    
    # Final summary
    print("\n" + "=" * 40)
    print("BATCH GENERATION COMPLETE")
    print(f"Successfully generated: {successful_maps}/50 maps")
    print(f"Failed: {failed_maps}/50 maps")
    print(f"Success rate: {100*successful_maps/50:.1f}%")
    print(f"Total routes optimized: {total_routes}")
    print(f"Average routes per map: {total_routes/max(1,successful_maps):.1f}")
    
    # Get learning insights
    if successful_maps > 0:
        wrapper = MicrobiologicalQwenWrapper(enable_learning=True)
        insights = wrapper.get_learning_insights()
        
        print(f"\nTraining Data Summary:")
        print(f"Total training sessions: {insights['total_sessions']}")
        print(f"Sessions with feedback: {insights['rated_sessions']}")
        print(f"Learning coverage: {insights['learning_coverage']:.1%}")
        print(f"Data quality score: {insights['data_quality_score']:.2f}")
    
    print("=" * 40)

def generate_varied_complexity_maps():
    """Generate maps with specific complexity patterns"""
    
    print("GENERATING VARIED COMPLEXITY MAPS")
    print("=" * 40)
    
    generator = AerialMapGenerator()
    
    # Complexity patterns
    patterns = [
        # Simple maps (4-6 towns)
        {"count": 10, "min_towns": 4, "max_towns": 6, "prefix": "simple"},
        # Medium maps (7-10 towns) 
        {"count": 20, "min_towns": 7, "max_towns": 10, "prefix": "medium"},
        # Complex maps (11-15 towns)
        {"count": 15, "min_towns": 11, "max_towns": 15, "prefix": "complex"},
        # Very complex maps (16-20 towns)
        {"count": 5, "min_towns": 16, "max_towns": 20, "prefix": "very_complex"}
    ]
    
    total_generated = 0
    
    for pattern in patterns:
        print(f"\nGenerating {pattern['count']} {pattern['prefix']} maps ({pattern['min_towns']}-{pattern['max_towns']} towns)")
        
        maps = generator.generate_batch_maps(
            count=pattern["count"],
            min_towns=pattern["min_towns"], 
            max_towns=pattern["max_towns"]
        )
        
        total_generated += len(maps)
        print(f"Generated {len(maps)} {pattern['prefix']} maps")
    
    print(f"\nTotal maps generated: {total_generated}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--varied":
        generate_varied_complexity_maps()
    else:
        generate_50_maps()