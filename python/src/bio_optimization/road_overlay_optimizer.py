#!/usr/bin/env python3
"""
Road Overlay Optimizer
Creates optimized road structure overlays on aerial maps using AI and microbiological algorithms
"""

import cv2
import numpy as np
import json
from typing import Dict, List, Any, Tuple
import os
from ..ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper
from ..map_generation.map_encoder import MapEncoder

class RoadOverlayOptimizer:
    """
    Generates optimized road overlays using AI analysis and microbiological algorithms
    """
    
    def __init__(self, api_key: str = None):
        self.ai_wrapper = MicrobiologicalQwenWrapper(api_key)
        self.encoder = MapEncoder()
        self.output_folder = "optimized_maps"  # For PNG files
        self.results_folder = "optimization_results"  # For JSON files
        
        os.makedirs(self.output_folder, exist_ok=True)
        os.makedirs(self.results_folder, exist_ok=True)
    
    def optimize_map_roads(self, map_id: str) -> Dict[str, Any]:
        """
        Complete pipeline: encode map, optimize with AI, generate overlay
        """
        
        print(f"Optimizing roads for map: {map_id}")
        
        # Step 1: Encode map to data
        print("Step 1: Encoding map data...")
        encoded_data = self.encoder.encode_map_to_data(map_id)
        
        # Step 2: AI optimization using microbiological principles
        print("Step 2: AI optimization with microbiological principles...")
        optimization_result = self.ai_wrapper.optimize_road_network(encoded_data)
        
        # Step 3: Generate visual road overlay
        print("Step 3: Generating road overlay...")
        overlay_result = self._create_road_overlay(encoded_data, optimization_result)
        
        # Step 4: Combine results
        final_result = {
            'map_id': map_id,
            'encoded_data': encoded_data,
            'ai_optimization': optimization_result,
            'visual_overlay': overlay_result,
            'optimization_summary': self._create_optimization_summary(optimization_result)
        }
        
        # Save comprehensive results
        self._save_optimization_results(map_id, final_result)
        
        return final_result
    
    def _create_road_overlay(self, encoded_data: Dict[str, Any], optimization_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create visual road overlay on the original map
        """
        
        # Load original map image
        map_id = encoded_data['map_id']
        original_image_path = f"maps/{map_id}.png"
        
        if not os.path.exists(original_image_path):
            raise FileNotFoundError(f"Original map not found: {original_image_path}")
        
        # Load image
        original_image = cv2.imread(original_image_path, cv2.IMREAD_GRAYSCALE)
        
        # Create colored version for overlay
        overlay_image = cv2.cvtColor(original_image, cv2.COLOR_GRAY2BGR)
        
        # Draw optimized routes
        routes = optimization_result.get('optimized_routes', [])
        
        overlay_stats = {
            'total_routes': len(routes),
            'route_types': {},
            'total_road_length': 0.0
        }
        
        # Draw each route with appropriate styling
        for route in routes:
            start = route['start']
            end = route['end']
            route_type = route.get('type', 'primary')
            road_class = route.get('road_class', 'local_road')
            width = route.get('width', 2)
            
            # Color coding for different road types
            color = self._get_road_color(road_class)
            thickness = self._get_road_thickness(road_class)
            
            # Draw the road
            cv2.line(overlay_image, 
                    (start['x'], start['y']), 
                    (end['x'], end['y']), 
                    color, thickness)
            
            # Add route statistics
            if route_type not in overlay_stats['route_types']:
                overlay_stats['route_types'][route_type] = 0
            overlay_stats['route_types'][route_type] += 1
            overlay_stats['total_road_length'] += route['distance']
        
        # Highlight towns
        towns = encoded_data['town_data']['towns']
        for town in towns:
            x, y = town['position']['x'], town['position']['y']
            size = town['size']
            
            # Draw town marker
            cv2.circle(overlay_image, (x, y), size + 2, (0, 255, 255), 2)  # Yellow outline
            
            # Add town ID
            cv2.putText(overlay_image, f"T{town['id']}", 
                       (x - 10, y - size - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Add legend
        overlay_image = self._add_legend(overlay_image)
        
        # Save overlay image
        overlay_path = f"{self.output_folder}/{map_id}_road_overlay.png"
        cv2.imwrite(overlay_path, overlay_image)
        
        return {
            'overlay_path': overlay_path,
            'statistics': overlay_stats,
            'image_dimensions': {'width': overlay_image.shape[1], 'height': overlay_image.shape[0]}
        }
    
    def _get_road_color(self, road_class: str) -> Tuple[int, int, int]:
        """
        Get BGR color for road class
        """
        
        colors = {
            'highway': (0, 0, 255),      # Red
            'major_road': (0, 165, 255), # Orange  
            'local_road': (0, 255, 0)    # Green
        }
        
        return colors.get(road_class, (255, 255, 255))  # White default
    
    def _get_road_thickness(self, road_class: str) -> int:
        """
        Get line thickness for road class
        """
        
        thickness = {
            'highway': 4,
            'major_road': 3,
            'local_road': 2
        }
        
        return thickness.get(road_class, 2)
    
    def _add_legend(self, image: np.ndarray) -> np.ndarray:
        """
        Add legend to the overlay image
        """
        
        legend_height = 120
        legend_width = 200
        legend_x = image.shape[1] - legend_width - 10
        legend_y = 10
        
        # Create legend background
        cv2.rectangle(image, 
                     (legend_x, legend_y), 
                     (legend_x + legend_width, legend_y + legend_height),
                     (50, 50, 50), -1)
        
        # Add legend items
        legend_items = [
            ("Highway", (0, 0, 255), 4),
            ("Major Road", (0, 165, 255), 3),
            ("Local Road", (0, 255, 0), 2),
            ("Towns", (0, 255, 255), 2)
        ]
        
        y_offset = legend_y + 20
        for item, color, thickness in legend_items:
            # Draw line sample
            cv2.line(image, 
                    (legend_x + 10, y_offset), 
                    (legend_x + 40, y_offset),
                    color, thickness)
            
            # Add text
            cv2.putText(image, item,
                       (legend_x + 50, y_offset + 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            y_offset += 25
        
        return image
    
    def _create_optimization_summary(self, optimization_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create summary of optimization results
        """
        
        routes = optimization_result.get('optimized_routes', [])
        
        summary = {
            'total_routes': len(routes),
            'route_breakdown': {},
            'efficiency_metrics': {},
            'microbiological_principles_used': optimization_result.get('microbiological_principles_applied', {}),
            'ai_analysis_length': len(optimization_result.get('ai_analysis', ''))
        }
        
        # Route breakdown by type
        for route in routes:
            route_type = route.get('type', 'unknown')
            if route_type not in summary['route_breakdown']:
                summary['route_breakdown'][route_type] = {'count': 0, 'total_length': 0.0}
            
            summary['route_breakdown'][route_type]['count'] += 1
            summary['route_breakdown'][route_type]['total_length'] += route['distance']
        
        # Calculate efficiency metrics
        if routes:
            total_length = sum(route['distance'] for route in routes)
            avg_length = total_length / len(routes)
            
            summary['efficiency_metrics'] = {
                'total_network_length': total_length,
                'average_route_length': avg_length,
                'network_density': len(routes) / total_length if total_length > 0 else 0,
                'connectivity_score': len(routes) / (len(routes) + 1)  # Simple connectivity measure
            }
        
        return summary
    
    def _save_optimization_results(self, map_id: str, results: Dict[str, Any]) -> None:
        """
        Save comprehensive optimization results
        """
        
        # Create results without the large base64 image for JSON storage
        json_results = results.copy()
        if 'encoded_data' in json_results and 'base64_image' in json_results['encoded_data']:
            json_results['encoded_data'] = json_results['encoded_data'].copy()
            json_results['encoded_data']['base64_image'] = f"[Base64 image data - {len(results['encoded_data']['base64_image'])} characters]"
        
        # Save to JSON
        results_path = f"{self.results_folder}/{map_id}_optimization_results.json"
        with open(results_path, 'w') as f:
            json.dump(json_results, f, indent=2)
        
        print(f"Optimization results saved: {results_path}")
    
    def batch_optimize_maps(self, map_ids: List[str] = None) -> List[Dict[str, Any]]:
        """
        Optimize multiple maps in batch
        """
        
        if map_ids is None:
            # Get all available maps
            from ..map_generation.aerial_map_generator import AerialMapGenerator
            generator = AerialMapGenerator()
            map_ids = generator.get_all_maps()
        
        if not map_ids:
            print("No maps available for optimization")
            return []
        
        results = []
        
        print(f"Batch optimizing {len(map_ids)} maps...")
        
        for i, map_id in enumerate(map_ids, 1):
            print(f"\nOptimizing map {i}/{len(map_ids)}: {map_id}")
            
            try:
                result = self.optimize_map_roads(map_id)
                results.append(result)
                print(f"SUCCESS: Map {map_id} optimized successfully")
                
            except Exception as e:
                print(f"ERROR: Map {map_id} optimization failed: {e}")
                results.append({'map_id': map_id, 'error': str(e)})
        
        # Create batch summary
        batch_summary = {
            'total_maps': len(map_ids),
            'successful_optimizations': len([r for r in results if 'error' not in r]),
            'failed_optimizations': len([r for r in results if 'error' in r]),
            'results': results
        }
        
        # Save batch summary
        batch_path = f"{self.output_folder}/batch_optimization_summary.json"
        with open(batch_path, 'w') as f:
            json.dump(batch_summary, f, indent=2)
        
        print(f"\nBatch optimization complete: {batch_summary['successful_optimizations']}/{batch_summary['total_maps']} successful")
        print(f"Batch summary saved: {batch_path}")
        
        return results
    
    def visualize_optimization_comparison(self, map_id: str) -> str:
        """
        Create side-by-side comparison of original and optimized maps
        """
        
        # Load original map
        original_path = f"maps/{map_id}.png"
        optimized_path = f"{self.output_folder}/{map_id}_road_overlay.png"
        
        if not os.path.exists(original_path) or not os.path.exists(optimized_path):
            raise FileNotFoundError("Original or optimized map not found")
        
        original = cv2.imread(original_path)
        optimized = cv2.imread(optimized_path)
        
        # Ensure same height
        height = max(original.shape[0], optimized.shape[0])
        
        if original.shape[0] != height:
            original = cv2.resize(original, (original.shape[1], height))
        if optimized.shape[0] != height:
            optimized = cv2.resize(optimized, (optimized.shape[1], height))
        
        # Create side-by-side comparison
        comparison = np.hstack([original, optimized])
        
        # Add labels
        cv2.putText(comparison, "Original", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(comparison, "Optimized", (original.shape[1] + 10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Save comparison
        comparison_path = f"{self.output_folder}/{map_id}_comparison.png"
        cv2.imwrite(comparison_path, comparison)
        
        print(f"Comparison saved: {comparison_path}")
        return comparison_path

def main():
    """
    Demo of the road overlay optimizer
    """
    
    print("Road Overlay Optimizer Demo")
    print("=" * 40)
    
    # Check if API is configured
    try:
        optimizer = RoadOverlayOptimizer()
        if not optimizer.ai_wrapper.test_connection():
            print("Warning: AI connection failed. Check API configuration.")
            return
    except Exception as e:
        print(f"Error initializing optimizer: {e}")
        return
    
    # Generate a demo map if none exist
    from ..map_generation.aerial_map_generator import AerialMapGenerator
    generator = AerialMapGenerator()
    available_maps = generator.get_all_maps()
    
    if not available_maps:
        print("No maps found. Generating demo map...")
        map_data = generator.generate_aerial_map(num_towns=7, map_id="road_demo")
        map_id = "road_demo"
    else:
        map_id = available_maps[0]
        print(f"Using existing map: {map_id}")
    
    # Optimize the map
    print(f"\nOptimizing map: {map_id}")
    try:
        result = optimizer.optimize_map_roads(map_id)
        
        # Display results
        print(f"\nOptimization Complete!")
        print(f"Map: {result['map_id']}")
        print(f"Towns: {result['encoded_data']['town_data']['count']}")
        print(f"Generated routes: {result['optimization_summary']['total_routes']}")
        print(f"Total road length: {result['optimization_summary']['efficiency_metrics']['total_network_length']:.1f}")
        print(f"Overlay saved: {result['visual_overlay']['overlay_path']}")
        
        # Create comparison visualization
        comparison_path = optimizer.visualize_optimization_comparison(map_id)
        print(f"Comparison saved: {comparison_path}")
        
    except Exception as e:
        print(f"Optimization failed: {e}")

if __name__ == "__main__":
    main()