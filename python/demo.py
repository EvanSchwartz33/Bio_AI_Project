#!/usr/bin/env python3
"""
Unified CLI Demo Interface for Bio-Inspired Infrastructure Optimization
Combines all demonstration functionality into a single interactive interface
"""

import os
import sys
import json
import argparse
from typing import List, Dict, Any, Optional

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import all components
from src.map_generation.aerial_map_generator import AerialMapGenerator
from src.map_generation.map_encoder import MapEncoder
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
from src.bio_optimization.road_overlay_optimizer import RoadOverlayOptimizer
from src.data_management.training_data_manager import TrainingDataManager


class BioDemoInterface:
    """
    Unified CLI interface for all bio-inspired infrastructure optimization demos
    """
    
    def __init__(self):
        self.generator = AerialMapGenerator()
        self.encoder = MapEncoder()
        self.optimizer = None
        self.road_optimizer = None
        self.training_manager = None
        
        # Check API configuration
        self.api_key = os.getenv('QWEN_API_KEY')
        self.use_ai = bool(self.api_key)
        
        if self.use_ai:
            try:
                test_wrapper = MicrobiologicalQwenWrapper(self.api_key)
                if test_wrapper.test_connection():
                    print("SUCCESS: AI connection verified")
                else:
                    print("WARNING: AI connection failed - using computational fallback")
                    self.use_ai = False
            except Exception as e:
                print(f"WARNING: AI initialization failed - using computational fallback: {e}")
                self.use_ai = False
        else:
            print("INFO: No QWEN_API_KEY found - using computational algorithms")
    
    def run_interactive_menu(self):
        """
        Run interactive menu system
        """
        
        print("\n" + "=" * 70)
        print("BIO-INSPIRED INFRASTRUCTURE OPTIMIZATION - INTERACTIVE DEMO")
        print("Using Physarum polycephalum (slime mold) algorithms")
        print("=" * 70)
        
        while True:
            print("\nAvailable Demos:")
            print("1. Quick Single Map Demo")
            print("2. Complete System Pipeline Demo") 
            print("3. Terrain Barriers Demo")
            print("4. Learning System Demo")
            print("5. Batch Processing Demo")
            print("6. Custom Map Generation")
            print("7. API Testing")
            print("8. View Generated Files")
            print("0. Exit")
            
            try:
                choice = input("\nSelect demo (0-8): ").strip()
                
                if choice == '0':
                    print("Goodbye!")
                    break
                elif choice == '1':
                    self._quick_demo_menu()
                elif choice == '2':
                    self._complete_pipeline_menu()
                elif choice == '3':
                    self._terrain_demo_menu()
                elif choice == '4':
                    self._learning_demo_menu()
                elif choice == '5':
                    self._batch_demo_menu()
                elif choice == '6':
                    self._custom_map_menu()
                elif choice == '7':
                    self._api_test_menu()
                elif choice == '8':
                    self._view_files_menu()
                else:
                    print("Invalid choice. Please select 0-8.")
                    
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"ERROR: {e}")
    
    def _quick_demo_menu(self):
        """Quick single map demonstration with options"""
        
        print("\n" + "-" * 50)
        print("QUICK SINGLE MAP DEMO")
        print("-" * 50)
        
        # Get parameters
        try:
            num_towns = int(input("Number of towns (5-15, default 8): ") or "8")
            num_towns = max(5, min(15, num_towns))
            
            map_id = input("Map ID (default 'quick_demo'): ") or "quick_demo"
            
            enable_learning = input("Enable learning system (y/n, default n): ").lower().startswith('y')
            
        except ValueError:
            print("Invalid input, using defaults")
            num_towns = 8
            map_id = "quick_demo"
            enable_learning = False
        
        print(f"\nGenerating map with {num_towns} towns...")
        
        # Generate map
        map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
        print(f"SUCCESS: Generated {map_data['image_path']}")
        print(f"Terrain barriers: {len(map_data.get('terrain_barriers', []))}")
        
        # Optimize
        try:
            if not self.road_optimizer:
                self.road_optimizer = RoadOverlayOptimizer(self.api_key if self.use_ai else None)
            
            result = self.road_optimizer.optimize_map_roads(map_id)
            
            summary = result['optimization_summary']
            print(f"SUCCESS: Generated {summary['total_routes']} optimized routes")
            print(f"Total network length: {summary['efficiency_metrics']['total_network_length']:.1f} units")
            print(f"Visual overlay: {result['visual_overlay']['overlay_path']}")
            
            # Create comparison
            comparison_path = self.road_optimizer.visualize_optimization_comparison(map_id)
            print(f"Comparison visualization: {comparison_path}")
            
            if enable_learning and result.get('training_session_id'):
                self._collect_feedback(result['training_session_id'])
                
        except Exception as e:
            print(f"ERROR: Optimization failed: {e}")
    
    def _complete_pipeline_menu(self):
        """Complete system pipeline demonstration"""
        
        print("\n" + "-" * 50)
        print("COMPLETE SYSTEM PIPELINE DEMO")
        print("-" * 50)
        
        try:
            num_maps = int(input("Number of maps to generate (1-10, default 3): ") or "3")
            num_maps = max(1, min(10, num_maps))
            
            min_towns = int(input("Minimum towns per map (4-8, default 6): ") or "6")
            max_towns = int(input("Maximum towns per map (8-15, default 10): ") or "10")
            
            min_towns = max(4, min(8, min_towns))
            max_towns = max(min_towns, min(15, max_towns))
            
        except ValueError:
            print("Invalid input, using defaults")
            num_maps = 3
            min_towns = 6
            max_towns = 10
        
        print(f"\nRunning complete pipeline for {num_maps} maps...")
        print(f"Towns per map: {min_towns}-{max_towns}")
        
        # Generate maps
        print("\n1. GENERATING MAPS")
        demo_maps = []
        
        for i in range(num_maps):
            num_towns = min_towns + (i * (max_towns - min_towns) // max(1, num_maps - 1))
            map_id = f"pipeline_demo_{i+1:02d}"
            
            print(f"  Creating map {i+1}: {map_id} with {num_towns} towns")
            map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
            demo_maps.append(map_data)
        
        print(f"SUCCESS: Generated {len(demo_maps)} maps")
        
        # Encode maps
        print("\n2. ENCODING MAPS")
        encoded_maps = []
        
        for map_data in demo_maps:
            map_id = map_data['map_id']
            print(f"  Encoding: {map_id}")
            
            encoded_data = self.encoder.encode_map_to_data(map_id)
            self.encoder.save_encoded_data(map_id, encoded_data)
            encoded_maps.append(encoded_data)
        
        print(f"SUCCESS: Encoded {len(encoded_maps)} maps")
        
        # Optimize
        print("\n3. OPTIMIZING ROAD NETWORKS")
        
        if not self.road_optimizer:
            self.road_optimizer = RoadOverlayOptimizer(self.api_key if self.use_ai else None)
        
        optimization_results = []
        
        for map_data in demo_maps:
            map_id = map_data['map_id']
            print(f"  Optimizing: {map_id}")
            
            try:
                result = self.road_optimizer.optimize_map_roads(map_id)
                optimization_results.append(result)
                
                summary = result['optimization_summary']
                print(f"    Routes: {summary['total_routes']}")
                print(f"    Length: {summary['efficiency_metrics']['total_network_length']:.1f}")
                
            except Exception as e:
                print(f"    ERROR: {e}")
        
        print(f"SUCCESS: Optimized {len(optimization_results)} maps")
        
        # Generate comparisons
        print("\n4. CREATING VISUALIZATIONS")
        
        for result in optimization_results:
            map_id = result['map_id']
            try:
                comparison_path = self.road_optimizer.visualize_optimization_comparison(map_id)
                print(f"  Created comparison for {map_id}")
            except Exception as e:
                print(f"  ERROR creating comparison for {map_id}: {e}")
        
        # Summary
        if optimization_results:
            self._display_pipeline_summary(optimization_results)
    
    def _terrain_demo_menu(self):
        """Terrain barriers focused demonstration"""
        
        print("\n" + "-" * 50)
        print("TERRAIN BARRIERS DEMO")
        print("-" * 50)
        
        try:
            num_maps = int(input("Number of maps (1-5, default 3): ") or "3")
            num_maps = max(1, min(5, num_maps))
            
            num_towns = int(input("Towns per map (5-12, default 8): ") or "8")
            num_towns = max(5, min(12, num_towns))
            
        except ValueError:
            print("Invalid input, using defaults")
            num_maps = 3
            num_towns = 8
        
        print(f"\nGenerating {num_maps} maps with terrain barriers...")
        
        if not self.optimizer:
            self.optimizer = MicrobiologicalQwenWrapper(enable_learning=False)
        
        results = []
        
        for i in range(num_maps):
            map_id = f"terrain_demo_{i+1}"
            print(f"\nMap {i+1}: {map_id}")
            
            # Generate map
            map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
            self.generator.visualize_map_data(map_id)
            
            # Analyze terrain
            mountains = [b for b in map_data['terrain_barriers'] if b['type'] == 'mountain']
            rivers = [b for b in map_data['terrain_barriers'] if b['type'] == 'river']
            
            print(f"  Towns: {len(map_data['towns'])}")
            print(f"  Mountains: {len(mountains)} (3x cost)")
            print(f"  Rivers: {len(rivers)} (2x cost)")
            
            # Optimize with terrain awareness
            optimization_result = self.optimizer.optimize_road_network(map_data)
            routes = optimization_result['optimized_routes']
            
            # Analyze routes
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
            print(f"  Terrain cost impact: {terrain_penalty:.1f} units ({terrain_penalty/total_distance*100:.1f}% increase)")
            
            results.append({
                'map_id': map_id,
                'map_data': map_data,
                'optimization_result': optimization_result,
                'analysis': {
                    'total_routes': len(routes),
                    'clear_routes': len(clear_routes),
                    'river_routes': len(river_routes),
                    'mountain_routes': len(mountain_routes),
                    'terrain_penalty_percentage': terrain_penalty/total_distance*100 if total_distance > 0 else 0
                }
            })
        
        # Display summary
        self._display_terrain_summary(results)
        
        # Save results
        with open('optimization_results/terrain_demo_results.json', 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nResults saved to: optimization_results/terrain_demo_results.json")
    
    def _learning_demo_menu(self):
        """Learning system demonstration"""
        
        print("\n" + "-" * 50)
        print("LEARNING SYSTEM DEMO")
        print("-" * 50)
        
        try:
            num_maps = int(input("Number of training maps (2-5, default 3): ") or "3")
            num_maps = max(2, min(5, num_maps))
            
            simulate_feedback = input("Simulate user feedback (y/n, default y): ").lower() != 'n'
            
        except ValueError:
            print("Invalid input, using defaults")
            num_maps = 3
            simulate_feedback = True
        
        print(f"\nRunning learning system demo with {num_maps} maps...")
        
        # Initialize with learning enabled
        if not self.optimizer:
            self.optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
        
        # Generate training maps
        print("\n1. GENERATING TRAINING MAPS")
        training_maps = []
        
        for i in range(num_maps):
            num_towns = 5 + i * 2  # 5, 7, 9, etc.
            map_id = f"learning_demo_{i+1:02d}"
            
            print(f"  Map {i+1}: {map_id} with {num_towns} towns")
            map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
            training_maps.append(map_data)
        
        # Process and optimize
        print("\n2. OPTIMIZATION & DATA COLLECTION")
        optimization_results = []
        
        for map_data in training_maps:
            map_id = map_data['map_id']
            print(f"  Processing: {map_id}")
            
            # Encode and optimize
            encoded_data = self.encoder.encode_map_to_data(map_id)
            result = self.optimizer.optimize_road_network(encoded_data)
            optimization_results.append((map_id, result))
            
            session_id = result.get('training_session_id')
            if session_id:
                print(f"    Training session: {session_id}")
                print(f"    Routes: {len(result['optimized_routes'])}")
        
        # Simulate feedback
        if simulate_feedback:
            print("\n3. SIMULATING USER FEEDBACK")
            
            feedback_scenarios = [
                (8.5, "Excellent connectivity and efficiency"),
                (7.2, "Good routes but could use more redundancy"),
                (9.1, "Perfect balance of efficiency and robustness"),
                (6.8, "Adequate but some routes seem suboptimal"),
                (8.9, "Great terrain awareness and cost optimization")
            ]
            
            for i, (map_id, result) in enumerate(optimization_results):
                session_id = result.get('training_session_id')
                if session_id and i < len(feedback_scenarios):
                    rating, feedback = feedback_scenarios[i]
                    self.optimizer.add_feedback(session_id, rating, feedback)
                    print(f"  {map_id}: Rating {rating}/10 - {feedback}")
        
        # Analyze learning
        print("\n4. LEARNING INSIGHTS ANALYSIS")
        insights = self.optimizer.get_learning_insights()
        
        print(f"Total training sessions: {insights['total_sessions']}")
        print(f"Sessions with feedback: {insights['rated_sessions']}")
        print(f"Average rating: {insights['average_rating']:.2f}/10")
        print(f"Learning coverage: {insights['learning_coverage']:.1%}")
        
        # Test improvement
        print("\n5. TESTING OPTIMIZATION IMPROVEMENT")
        
        test_map = self.generator.generate_aerial_map(num_towns=6, map_id="learning_test")
        test_encoded = self.encoder.encode_map_to_data("learning_test")
        
        print("  Optimizing new map with learned insights...")
        improved_result = self.optimizer.optimize_road_network(test_encoded)
        
        print(f"  Generated {len(improved_result['optimized_routes'])} routes")
        
        ai_analysis = improved_result.get('ai_analysis', '')
        if 'LEARNED OPTIMIZATION INSIGHTS' in ai_analysis:
            print("  SUCCESS: Learning insights applied to optimization")
        else:
            print("  Using computational fallback (no AI learning visible)")
        
        # Export knowledge
        export_path = self.optimizer.export_learned_knowledge()
        if export_path:
            print(f"  Knowledge exported to: {export_path}")
    
    def _batch_demo_menu(self):
        """Batch processing demonstration"""
        
        print("\n" + "-" * 50)
        print("BATCH PROCESSING DEMO")
        print("-" * 50)
        
        try:
            num_maps = int(input("Number of maps to generate (5-20, default 10): ") or "10")
            num_maps = max(5, min(20, num_maps))
            
            min_towns = int(input("Minimum towns (4-6, default 5): ") or "5")
            max_towns = int(input("Maximum towns (10-15, default 12): ") or "12")
            
            optimize_all = input("Optimize all generated maps (y/n, default y): ").lower() != 'n'
            
        except ValueError:
            print("Invalid input, using defaults")
            num_maps = 10
            min_towns = 5
            max_towns = 12
            optimize_all = True
        
        print(f"\nGenerating {num_maps} maps for batch processing...")
        
        # Generate batch
        batch_maps = []
        for i in range(num_maps):
            num_towns = min_towns + (i % (max_towns - min_towns + 1))
            map_id = f"batch_demo_{i+1:03d}"
            
            print(f"  Map {i+1}/{num_maps}: {map_id} ({num_towns} towns)", end=" ")
            
            try:
                map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
                barriers = len(map_data.get('terrain_barriers', []))
                print(f"- {barriers} barriers")
                batch_maps.append(map_data)
            except Exception as e:
                print(f"ERROR: {e}")
        
        print(f"SUCCESS: Generated {len(batch_maps)} maps")
        
        if optimize_all and batch_maps:
            print(f"\nOptimizing {len(batch_maps)} maps...")
            
            if not self.road_optimizer:
                self.road_optimizer = RoadOverlayOptimizer(self.api_key if self.use_ai else None)
            
            successful_optimizations = 0
            failed_optimizations = 0
            
            for i, map_data in enumerate(batch_maps, 1):
                map_id = map_data['map_id']
                print(f"  Optimizing {i}/{len(batch_maps)}: {map_id}", end=" ")
                
                try:
                    result = self.road_optimizer.optimize_map_roads(map_id)
                    routes = result['optimization_summary']['total_routes']
                    print(f"- {routes} routes")
                    successful_optimizations += 1
                except Exception as e:
                    print(f"ERROR: {e}")
                    failed_optimizations += 1
            
            print(f"\nBatch processing complete:")
            print(f"  Successful optimizations: {successful_optimizations}")
            print(f"  Failed optimizations: {failed_optimizations}")
            print(f"  Success rate: {successful_optimizations/(successful_optimizations+failed_optimizations)*100:.1f}%")
    
    def _custom_map_menu(self):
        """Custom map generation with full control"""
        
        print("\n" + "-" * 50)
        print("CUSTOM MAP GENERATION")
        print("-" * 50)
        
        try:
            # Map dimensions
            width = int(input("Map width (500-2000, default 1000): ") or "1000")
            height = int(input("Map height (400-1600, default 800): ") or "800")
            
            width = max(500, min(2000, width))
            height = max(400, min(1600, height))
            
            # Towns
            num_towns = int(input("Number of towns (3-20, default 8): ") or "8")
            num_towns = max(3, min(20, num_towns))
            
            # Map ID
            map_id = input("Map ID (default 'custom_map'): ") or "custom_map"
            
            # Options
            create_visualization = input("Create visualization (y/n, default y): ").lower() != 'n'
            optimize_routes = input("Optimize routes (y/n, default y): ").lower() != 'n'
            
        except ValueError:
            print("Invalid input, using defaults")
            width, height = 1000, 800
            num_towns = 8
            map_id = "custom_map"
            create_visualization = True
            optimize_routes = True
        
        print(f"\nGenerating custom map: {map_id}")
        print(f"Dimensions: {width}x{height}")
        print(f"Towns: {num_towns}")
        
        # Create custom generator
        custom_generator = AerialMapGenerator(width=width, height=height)
        
        # Generate map
        map_data = custom_generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
        
        print(f"SUCCESS: Generated {map_data['image_path']}")
        print(f"Towns: {len(map_data['towns'])}")
        print(f"Terrain barriers: {len(map_data.get('terrain_barriers', []))}")
        
        # Analyze terrain
        mountains = [b for b in map_data['terrain_barriers'] if b['type'] == 'mountain']
        rivers = [b for b in map_data['terrain_barriers'] if b['type'] == 'river']
        
        if mountains:
            print(f"Mountains: {len(mountains)}")
            for i, mountain in enumerate(mountains):
                center = mountain['center']
                print(f"  Mountain {i+1}: center({center['x']},{center['y']}) radius={mountain['base_radius']}")
        
        if rivers:
            print(f"Rivers: {len(rivers)}")
            for i, river in enumerate(rivers):
                print(f"  River {i+1}: {len(river['waypoints'])} waypoints, width={river['width']}")
        
        if create_visualization:
            print("\nCreating visualization...")
            custom_generator.visualize_map_data(map_id)
            print(f"Visualization saved: maps/{map_id}_visualization.png")
        
        if optimize_routes:
            print("\nOptimizing routes...")
            
            if not self.optimizer:
                self.optimizer = MicrobiologicalQwenWrapper(enable_learning=False)
            
            try:
                result = self.optimizer.optimize_road_network(map_data)
                routes = result['optimized_routes']
                
                print(f"SUCCESS: Generated {len(routes)} optimized routes")
                
                # Route analysis
                terrain_affected = sum(1 for r in routes if r.get('terrain_cost_multiplier', 1.0) > 1.0)
                total_distance = sum(r['distance'] for r in routes)
                total_cost = sum(r.get('adjusted_cost', r['distance']) for r in routes)
                
                print(f"Total distance: {total_distance:.1f} units")
                print(f"Terrain-adjusted cost: {total_cost:.1f} units")
                print(f"Terrain penalty: {((total_cost/total_distance)-1)*100:.1f}%")
                print(f"Routes affected by terrain: {terrain_affected}/{len(routes)}")
                
            except Exception as e:
                print(f"ERROR: Route optimization failed: {e}")
    
    def _api_test_menu(self):
        """API connectivity testing"""
        
        print("\n" + "-" * 50)
        print("API CONNECTIVITY TESTING")
        print("-" * 50)
        
        if not self.api_key:
            print("No QWEN_API_KEY found in environment")
            print("Set QWEN_API_KEY to test AI functionality")
            return
        
        print(f"API Key: {self.api_key[:10]}...{self.api_key[-5:]}")
        print("Testing connection...")
        
        try:
            from src.ai_wrappers.test_qwen_api import test_qwen_api, test_model_variants
            
            # Basic test
            success = test_qwen_api()
            
            if success:
                print("\nTesting model variants...")
                test_model_variants()
            
        except Exception as e:
            print(f"ERROR: API test failed: {e}")
    
    def _view_files_menu(self):
        """View generated files and statistics"""
        
        print("\n" + "-" * 50)
        print("GENERATED FILES OVERVIEW")
        print("-" * 50)
        
        folders = {
            'maps': 'PNG map images',
            'generated_maps': 'JSON map data',
            'optimized_maps': 'PNG optimization visualizations',
            'optimization_results': 'JSON optimization results',
            'training_data': 'Learning system exports'
        }
        
        for folder, description in folders.items():
            if os.path.exists(folder):
                files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
                print(f"{folder}/ ({description}): {len(files)} files")
                
                if files and len(files) <= 10:
                    for file in sorted(files)[:5]:
                        print(f"  - {file}")
                    if len(files) > 5:
                        print(f"  ... and {len(files)-5} more")
                elif files:
                    print(f"  Latest: {sorted(files)[-1]}")
            else:
                print(f"{folder}/ ({description}): folder not found")
        
        # Show disk usage
        total_size = 0
        for folder in folders.keys():
            if os.path.exists(folder):
                for root, dirs, files in os.walk(folder):
                    for file in files:
                        filepath = os.path.join(root, file)
                        total_size += os.path.getsize(filepath)
        
        print(f"\nTotal disk usage: {total_size / (1024*1024):.1f} MB")
    
    def _collect_feedback(self, session_id: str):
        """Collect user feedback for learning system"""
        
        try:
            print("\nOptional: Provide feedback for learning system")
            rating = input("Rating (0-10, press Enter to skip): ").strip()
            
            if rating:
                rating = float(rating)
                rating = max(0, min(10, rating))
                
                feedback_text = input("Comments (optional): ").strip()
                
                if not self.optimizer:
                    self.optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
                
                self.optimizer.add_feedback(session_id, rating, feedback_text)
                print(f"Feedback recorded: {rating}/10")
                
        except Exception as e:
            print(f"ERROR recording feedback: {e}")
    
    def _display_pipeline_summary(self, results: List[Dict[str, Any]]):
        """Display summary of pipeline results"""
        
        print("\n" + "=" * 50)
        print("PIPELINE RESULTS SUMMARY")
        print("=" * 50)
        
        total_maps = len(results)
        total_routes = sum(r['optimization_summary']['total_routes'] for r in results)
        total_length = sum(r['optimization_summary']['efficiency_metrics']['total_network_length'] for r in results)
        
        print(f"Maps processed: {total_maps}")
        print(f"Total routes generated: {total_routes}")
        print(f"Total network length: {total_length:.1f} units")
        print(f"Average routes per map: {total_routes/total_maps:.1f}")
        print(f"Average network length: {total_length/total_maps:.1f} units")
        
        if results and 'ai_optimization' in results[0]:
            principles = results[0]['ai_optimization'].get('microbiological_principles_applied', {})
            if principles:
                print("\nMicrobiological principles applied:")
                for key, value in principles.items():
                    print(f"  - {key.title()}: {value}")
    
    def _display_terrain_summary(self, results: List[Dict[str, Any]]):
        """Display terrain analysis summary"""
        
        print("\n" + "=" * 50)
        print("TERRAIN ANALYSIS SUMMARY")
        print("=" * 50)
        
        total_maps = len(results)
        avg_barriers = sum(len(r['map_data']['terrain_barriers']) for r in results) / total_maps
        avg_penalty = sum(r['analysis']['terrain_penalty_percentage'] for r in results) / total_maps
        
        print(f"Maps analyzed: {total_maps}")
        print(f"Average terrain barriers per map: {avg_barriers:.1f}")
        print(f"Average terrain cost penalty: {avg_penalty:.1f}%")
        
        print("\nMicrobiological principles demonstrated:")
        principles = {
            'Efficiency': 'Routes avoid high-cost terrain when possible',
            'Adaptation': 'Algorithm adjusts to terrain constraints dynamically',
            'Hierarchy': 'Important connections maintained despite terrain costs',
            'Optimization': 'Balance between connectivity and traversal costs'
        }
        
        for principle, description in principles.items():
            print(f"  - {principle}: {description}")
    
    def run_command_line(self, args):
        """Run specific demo based on command line arguments"""
        
        if args.demo == 'quick':
            print("Running Quick Demo...")
            map_data = self.generator.generate_aerial_map(
                num_towns=args.towns, 
                map_id=args.map_id or "cli_quick"
            )
            
            if args.optimize:
                if not self.road_optimizer:
                    self.road_optimizer = RoadOverlayOptimizer(self.api_key if self.use_ai else None)
                
                result = self.road_optimizer.optimize_map_roads(map_data['map_id'])
                print(f"Generated {result['optimization_summary']['total_routes']} routes")
            
        elif args.demo == 'terrain':
            print(f"Running Terrain Demo with {args.sample_size} maps...")
            
            if not self.optimizer:
                self.optimizer = MicrobiologicalQwenWrapper(enable_learning=False)
            
            for i in range(args.sample_size):
                map_id = f"cli_terrain_{i+1}"
                map_data = self.generator.generate_aerial_map(num_towns=args.towns, map_id=map_id)
                result = self.optimizer.optimize_road_network(map_data) 
                
                routes = result['optimized_routes']
                terrain_affected = sum(1 for r in routes if r.get('terrain_cost_multiplier', 1.0) > 1.0)
                print(f"Map {i+1}: {len(routes)} routes, {terrain_affected} terrain-affected")
        
        elif args.demo == 'batch':
            print(f"Running Batch Demo with {args.sample_size} maps...")
            
            for i in range(args.sample_size):
                map_id = f"cli_batch_{i+1:03d}"
                num_towns = args.towns + (i % 3)  # Vary town count
                map_data = self.generator.generate_aerial_map(num_towns=num_towns, map_id=map_id)
                print(f"Generated {map_id} with {len(map_data['towns'])} towns")
        
        elif args.demo == 'learning':
            print("Running Learning Demo...")
            
            if not self.optimizer:
                self.optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
            
            # Generate and optimize maps
            for i in range(args.sample_size):
                map_id = f"cli_learning_{i+1}"
                map_data = self.generator.generate_aerial_map(num_towns=args.towns, map_id=map_id)
                encoded_data = self.encoder.encode_map_to_data(map_id)
                result = self.optimizer.optimize_road_network(encoded_data)
                
                if result.get('training_session_id'):
                    # Simulate feedback
                    rating = 7.0 + (i * 0.5)  # Improving ratings
                    self.optimizer.add_feedback(result['training_session_id'], rating, f"Auto feedback {i+1}")
            
            insights = self.optimizer.get_learning_insights()
            print(f"Learning complete: {insights['total_sessions']} sessions, {insights['average_rating']:.1f} avg rating")


def main():
    """
    Main entry point - handles both CLI and interactive modes
    """
    
    parser = argparse.ArgumentParser(
        description="Bio-Inspired Infrastructure Optimization Demo Interface",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python demo.py                          # Interactive menu
  python demo.py --demo quick             # Quick demo with defaults  
  python demo.py --demo terrain -s 5 -t 8 # Terrain demo, 5 maps, 8 towns each
  python demo.py --demo batch -s 10       # Batch processing demo
  python demo.py --demo learning -s 3     # Learning system demo
        """
    )
    
    parser.add_argument(
        '--demo', 
        choices=['quick', 'terrain', 'batch', 'learning'],
        help='Demo type to run (if not specified, runs interactive menu)'
    )
    
    parser.add_argument(
        '-s', '--sample-size',
        type=int,
        default=3,
        help='Number of maps to generate (default: 3)'
    )
    
    parser.add_argument(
        '-t', '--towns',
        type=int, 
        default=8,
        help='Number of towns per map (default: 8)'
    )
    
    parser.add_argument(
        '--map-id',
        type=str,
        help='Custom map ID (for single map demos)'
    )
    
    parser.add_argument(
        '--no-optimize',
        action='store_true',
        help='Skip route optimization (generation only)'
    )
    
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Force interactive mode even with other arguments'
    )
    
    args = parser.parse_args()
    args.optimize = not args.no_optimize
    
    # Initialize demo interface
    demo = BioDemoInterface()
    
    # Run appropriate mode
    if args.interactive or args.demo is None:
        demo.run_interactive_menu()
    else:
        demo.run_command_line(args)


if __name__ == "__main__":
    main()