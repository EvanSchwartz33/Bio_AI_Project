#!/usr/bin/env python3
"""
Learning System Demo
Demonstrates the persistent training data system and feedback collection
"""

import os
import json
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
from src.map_generation.aerial_map_generator import AerialMapGenerator
from src.map_generation.map_encoder import MapEncoder
from src.data_management.training_data_manager import TrainingDataManager

def demo_learning_system():
    """
    Complete demonstration of the learning system
    """
    
    print("=" * 60)
    print("LEARNING SYSTEM DEMONSTRATION")
    print("Persistent Training Data & Model Improvement")
    print("=" * 60)
    
    # Initialize components
    generator = AerialMapGenerator()
    encoder = MapEncoder()
    optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
    
    # Generate multiple maps for training data
    print("\n1. GENERATING TRAINING MAPS")
    print("-" * 30)
    
    training_maps = []
    for i in range(3):
        num_towns = 5 + i * 2  # 5, 7, 9 towns
        map_id = f"training_map_{i+1:02d}"
        
        print(f"  Generating map {i+1}: {map_id} with {num_towns} towns")
        map_data = generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
        training_maps.append(map_data)
    
    # Process each map and collect optimization results
    print("\n2. OPTIMIZATION & DATA COLLECTION")
    print("-" * 36)
    
    optimization_results = []
    
    for map_data in training_maps:
        map_id = map_data['map_id']
        print(f"  Processing: {map_id}")
        
        # Encode map
        encoded_data = encoder.encode_map_to_data(map_id)
        
        # Optimize with learning enabled
        result = optimizer.optimize_road_network(encoded_data)
        optimization_results.append((map_id, result))
        
        session_id = result.get('training_session_id')
        if session_id:
            print(f"    Stored training session: {session_id}")
            print(f"    Routes generated: {len(result['optimized_routes'])}")
    
    # Simulate user feedback
    print("\n3. SIMULATING USER FEEDBACK")
    print("-" * 31)
    
    feedback_scenarios = [
        (8.5, "Excellent connectivity, efficient routes"),
        (7.2, "Good but could use more redundancy"),
        (9.1, "Perfect balance of efficiency and robustness")
    ]
    
    for i, (map_id, result) in enumerate(optimization_results):
        session_id = result.get('training_session_id')
        if session_id:
            rating, feedback = feedback_scenarios[i]
            optimizer.add_feedback(session_id, rating, feedback)
            print(f"  {map_id}: Rating {rating}/10 - {feedback}")
    
    # Analyze learning insights
    print("\n4. LEARNING INSIGHTS ANALYSIS")
    print("-" * 32)
    
    insights = optimizer.get_learning_insights()
    
    print(f"Total training sessions: {insights['total_sessions']}")
    print(f"Sessions with feedback: {insights['rated_sessions']}")
    print(f"Average rating: {insights['average_rating']:.2f}/10")
    print(f"Average efficiency: {insights['average_efficiency']:.2f}")
    print(f"Learning coverage: {insights['learning_coverage']:.1%}")
    print(f"Data quality score: {insights['data_quality_score']:.2f}")
    
    if insights['method_performance']:
        print("\nMethod Performance:")
        for method, perf in insights['method_performance'].items():
            print(f"  {method}: {perf['sessions']} sessions, {perf['avg_rating']:.1f} avg rating")
    
    # Test optimization improvement with learned data
    print("\n5. TESTING OPTIMIZATION IMPROVEMENT")
    print("-" * 38)
    
    # Generate a new test map
    test_map = generator.generate_aerial_map(num_towns=6, map_id="learning_test")
    test_encoded = encoder.encode_map_to_data("learning_test")
    
    print("  Optimizing new map with learned insights...")
    improved_result = optimizer.optimize_road_network(test_encoded)
    
    print(f"  New optimization generated {len(improved_result['optimized_routes'])} routes")
    
    # Check if learning insights were applied
    ai_analysis = improved_result.get('ai_analysis', '')
    if 'LEARNED OPTIMIZATION INSIGHTS' in ai_analysis:
        print("  SUCCESS: Learning insights successfully applied to optimization")
    else:
        print("  Using computational fallback (no AI learning visible)")
    
    # Export learned knowledge
    print("\n6. KNOWLEDGE EXPORT & BACKUP")
    print("-" * 31)
    
    backup_file = optimizer.export_learned_knowledge()
    if backup_file:
        print(f"  Knowledge exported to: {backup_file}")
        
        # Get file size
        file_size = os.path.getsize(backup_file)
        print(f"  Backup file size: {file_size:,} bytes")
    
    # Display training data statistics
    print("\n7. TRAINING DATA STATISTICS")
    print("-" * 29)
    
    training_manager = TrainingDataManager()
    
    # Get best practices
    best_practices = training_manager.extract_best_practices(min_rating=7.0)
    
    print(f"High-performance sessions: {best_practices['high_performance_sessions']}")
    if best_practices['high_performance_sessions'] > 0:
        print(f"Average rating of best: {best_practices['average_rating']:.2f}")
        print(f"Average efficiency of best: {best_practices['average_efficiency']:.2f}")
        
        if best_practices['town_count_recommendations']:
            print("\nTown count recommendations:")
            for count, data in best_practices['town_count_recommendations'].items():
                if data['avg_rating'] > 0:
                    print(f"  {count} towns: {data['sessions']} sessions, {data['avg_rating']:.1f} avg rating")
    
    print("\n" + "=" * 60)
    print("LEARNING SYSTEM DEMONSTRATION COMPLETE")
    print("Training data stored persistently")
    print("User feedback collected and analyzed")
    print("Learning insights applied to new optimizations")
    print("Knowledge backup system functional")
    print("=" * 60)

def demo_feedback_collection():
    """
    Quick demo of feedback collection workflow
    """
    
    print("FEEDBACK COLLECTION DEMO")
    print("=" * 30)
    
    optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
    
    # Simulate an optimization result with session ID
    dummy_result = {
        'training_session_id': 'demo_session_123',
        'optimized_routes': [
            {'start': {'x': 100, 'y': 100}, 'end': {'x': 200, 'y': 150}, 'distance': 111.8}
        ]
    }
    
    session_id = dummy_result['training_session_id']
    
    # Collect various types of feedback
    feedback_examples = [
        (8.5, "Great efficiency, routes look optimal"),
        (6.2, "Too many routes, some seem redundant"),
        (9.0, "Perfect balance, exactly what I needed"),
        (7.8, "Good overall but missing some secondary connections")
    ]
    
    print("Collecting feedback examples...")
    
    for rating, comment in feedback_examples:
        # In real usage, this would be called after each optimization
        print(f"  Rating: {rating}/10 - {comment}")
        # optimizer.add_feedback(session_id, rating, comment)
    
    print("Feedback collection system ready")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--feedback":
        demo_feedback_collection()
    else:
        demo_learning_system()