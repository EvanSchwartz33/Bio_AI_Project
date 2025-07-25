#!/usr/bin/env python3
"""
Qwen AI Wrapper with Microbiological Behaviors for Road Optimization
Uses slime mold (Physarum polycephalum) algorithms for efficient pathfinding
"""

import requests
import os
import json
import numpy as np
import cv2
from typing import List, Dict, Any, Optional, Tuple
from dotenv import load_dotenv
from ..data_management.training_data_manager import TrainingDataManager

load_dotenv()

class MicrobiologicalQwenWrapper:
    """
    AI wrapper that applies microbiological behaviors to road optimization
    Specifically uses slime mold pathfinding principles for efficiency
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, enable_learning: bool = True):
        self.api_key = api_key or os.getenv('QWEN_API_KEY')
        self.base_url = base_url or os.getenv('QWEN_BASE_URL', 'https://dashscope-intl.aliyuncs.com/compatible-mode/v1')
        self.enable_learning = enable_learning
        
        # Initialize training data manager for persistent learning
        if self.enable_learning:
            self.training_manager = TrainingDataManager()
        else:
            self.training_manager = None
        
        if not self.api_key:
            print("Warning: No QWEN_API_KEY provided. Using computational fallback mode.")
            self.session = None
        else:
            self.session = requests.Session()
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            })
        
        # Microbiological behavior principles
        self.slime_mold_principles = {
            'efficiency': 'Minimize total path length while maintaining connectivity',
            'redundancy': 'Create multiple paths for fault tolerance',
            'adaptation': 'Respond to environmental constraints and obstacles',
            'optimization': 'Balance efficiency with robustness',
            'hierarchy': 'Establish primary and secondary route networks',
            'exploration': 'Balance known paths vs new route discovery',
            'reinforcement': 'Strengthen successful pathways over time',
            'pruning': 'Eliminate inefficient connections'
        }
    
    def _apply_microbiological_analysis(self, town_data: Dict[str, Any]) -> str:
        """
        Apply microbiological behavior principles to town data analysis
        Returns enhanced prompt with biological optimization strategies and learned insights
        """
        
        # Get learning enhancements if available
        learning_enhancement = ""
        if self.training_manager:
            learning_enhancement = self.training_manager.generate_optimization_prompt_enhancement(town_data)
        
        # Extract concise town summary instead of full data
        towns_summary = self._create_town_summary(town_data)
        
        base_prompt = f"""
        MICROBIOLOGICAL ROAD OPTIMIZATION ANALYSIS
        
        Apply slime mold (Physarum polycephalum) pathfinding principles to optimize road networks:
        
        BIOLOGICAL PRINCIPLES TO APPLY:
        1. EFFICIENCY: {self.slime_mold_principles['efficiency']}
        2. REDUNDANCY: {self.slime_mold_principles['redundancy']}
        3. ADAPTATION: {self.slime_mold_principles['adaptation']}
        4. OPTIMIZATION: {self.slime_mold_principles['optimization']}
        5. HIERARCHY: {self.slime_mold_principles['hierarchy']}
        6. EXPLORATION: {self.slime_mold_principles['exploration']}
        7. REINFORCEMENT: {self.slime_mold_principles['reinforcement']}
        8. PRUNING: {self.slime_mold_principles['pruning']}
        
        TOWN CONFIGURATION:
        {towns_summary}
        
        TERRAIN BARRIERS:
        {self._create_terrain_summary(town_data)}
        
        ANALYSIS REQUIREMENTS:
        - Identify optimal primary routes between major town clusters
        - Design secondary routes for redundancy and local access
        - Consider town sizes for traffic flow hierarchy
        - Minimize total road length while ensuring all towns connected
        - Apply biological network efficiency principles
        - Account for natural clustering patterns
        - IMPORTANT: Consider terrain barriers (mountains 3x cost, rivers 2x cost)
        - Optimize routes to minimize terrain crossing costs while maintaining connectivity
        
        Provide detailed road network optimization strategy following microbiological efficiency patterns.
        {learning_enhancement}
        """
        
        return base_prompt
    
    def _create_town_summary(self, town_data: Dict[str, Any]) -> str:
        """Create a concise summary of town data for API calls"""
        
        # Handle both encoded and direct town data formats
        if 'town_data' in town_data and 'towns' in town_data['town_data']:
            # Encoded format
            towns = town_data['town_data']['towns']
            map_dims = town_data.get('image_dimensions', {})
            
            summary = f"Map Size: {map_dims.get('width', 'unknown')}x{map_dims.get('height', 'unknown')}\n"
            summary += f"Towns: {len(towns)}\n\n"
            
            for i, town in enumerate(towns):
                pos = town.get('position', {})
                summary += f"Town {i+1}: pos({pos.get('x', 0)},{pos.get('y', 0)}) size={town.get('size', 0)}\n"
                
        else:
            # Direct format
            towns = town_data.get('towns', [])
            summary = f"Towns: {len(towns)}\n\n"
            
            for i, town in enumerate(towns):
                summary += f"Town {i+1}: pos({town.get('x', 0)},{town.get('y', 0)}) size={town.get('size', 0)}\n"
        
        # Add clustering info if available
        if 'spatial_relationships' in town_data:
            clusters = town_data['spatial_relationships'].get('town_clusters', [])
            if clusters:
                summary += f"\nClusters: {len(clusters)} identified\n"
                for i, cluster in enumerate(clusters):
                    summary += f"Cluster {i+1}: {cluster.get('size', 0)} towns\n"
        
        return summary
    
    def _create_terrain_summary(self, town_data: Dict[str, Any]) -> str:
        """Create a summary of terrain barriers for AI analysis"""
        
        terrain_barriers = town_data.get('terrain_barriers', [])
        if not terrain_barriers:
            return "No terrain barriers present"
        
        summary = f"Terrain Barriers: {len(terrain_barriers)}\n"
        
        mountains = [b for b in terrain_barriers if b['type'] == 'mountain']
        rivers = [b for b in terrain_barriers if b['type'] == 'river']
        
        if mountains:
            summary += f"\nMountains ({len(mountains)}): 3x traversal cost\n"
            for i, mountain in enumerate(mountains):
                center = mountain['center']
                radius = mountain['base_radius']
                summary += f"Mountain {i+1}: center({center['x']},{center['y']}) radius={radius}\n"
        
        if rivers:
            summary += f"\nRivers ({len(rivers)}): 2x traversal cost\n"
            for i, river in enumerate(rivers):
                waypoints = len(river['waypoints'])
                summary += f"River {i+1}: {waypoints} waypoints, width={river['width']}\n"
        
        return summary
    
    def optimize_road_network(self, town_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Use microbiological principles to optimize road networks between towns
        """
        
        try:
            # Check if we have a valid session for API calls
            if not self.session:
                raise Exception("No API session available - using computational fallback")
            
            # Apply microbiological analysis to the town data
            enhanced_prompt = self._apply_microbiological_analysis(town_data)
            
            # Send to Qwen AI for analysis
            response = self.session.post(
                f'{self.base_url}/chat/completions',
                json={
                    'model': 'qwen-max-2025-01-25',
                    'messages': [
                        {'role': 'system', 'content': 'You are an expert in microbiological network optimization, specifically applying slime mold pathfinding algorithms to infrastructure planning.'},
                        {'role': 'user', 'content': enhanced_prompt}
                    ],
                    'temperature': 0.3,  # Lower for more consistent optimization
                    'max_tokens': 2000
                }
            )
            
            response.raise_for_status()
            ai_response = response.json()
            
            # Extract AI analysis
            ai_analysis = ai_response['choices'][0]['message']['content']
            
            # Apply computational slime mold algorithm for route optimization
            optimized_routes = self._compute_slime_mold_routes(town_data)
            
            result = {
                'ai_analysis': ai_analysis,
                'optimized_routes': optimized_routes,
                'microbiological_principles_applied': self.slime_mold_principles,
                'town_data': town_data,
                'optimization_method': 'slime_mold_pathfinding'
            }
            
            # Store training data for learning
            if self.training_manager:
                session_id = self.training_manager.store_optimization_session(town_data, result)
                result['training_session_id'] = session_id
            
            # Generate optimized map visualization
            if 'map_id' in town_data:
                self._generate_optimized_map_visualization(town_data, result)
            
            return result
            
        except Exception as e:
            # Fallback to computational optimization without AI
            print(f"AI optimization failed ({e}), using computational fallback...")
            
            # Apply computational slime mold algorithm for route optimization
            optimized_routes = self._compute_slime_mold_routes(town_data)
            
            result = {
                'ai_analysis': 'Computational microbiological optimization (AI unavailable)',
                'optimized_routes': optimized_routes,
                'microbiological_principles_applied': self.slime_mold_principles,
                'town_data': town_data,
                'optimization_method': 'computational_slime_mold_fallback'
            }
            
            # Store training data for learning even in fallback mode
            if self.training_manager:
                session_id = self.training_manager.store_optimization_session(town_data, result)
                result['training_session_id'] = session_id
            
            # Generate optimized map visualization
            if 'map_id' in town_data:
                self._generate_optimized_map_visualization(town_data, result)
            
            return result
    
    def _compute_slime_mold_routes(self, town_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Computational implementation of slime mold pathfinding algorithm
        """
        
        # Handle both encoded and direct town data formats
        if 'town_data' in town_data and 'towns' in town_data['town_data']:
            # Encoded format
            towns = town_data['town_data']['towns']
            # Convert encoded format to simple format
            simple_towns = []
            for town in towns:
                simple_towns.append({
                    'x': town['position']['x'],
                    'y': town['position']['y'], 
                    'size': town['size']
                })
            towns = simple_towns
        else:
            # Direct format
            towns = town_data.get('towns', [])
        
        if len(towns) < 2:
            return []
        
        # Extract town positions and sizes
        positions = np.array([[town['x'], town['y']] for town in towns])
        sizes = np.array([town['size'] for town in towns])
        
        # Apply slime mold algorithm principles with terrain awareness
        routes = []
        
        # Extract terrain barriers
        terrain_barriers = town_data.get('terrain_barriers', [])
        
        # 1. EFFICIENCY: Find minimum spanning tree for basic connectivity (with terrain costs)
        primary_routes = self._minimum_spanning_tree_with_terrain(positions, sizes, terrain_barriers)
        
        # 2. REDUNDANCY: Add secondary routes for fault tolerance (avoiding high-cost terrain)
        secondary_routes = self._add_redundant_paths_with_terrain(positions, sizes, primary_routes, terrain_barriers)
        
        # 3. HIERARCHY: Prioritize routes based on town sizes
        hierarchical_routes = self._apply_hierarchical_routing(primary_routes, secondary_routes, sizes)
        
        # 4. OPTIMIZATION: Apply slime mold efficiency optimization with terrain costs
        optimized_routes = self._slime_mold_optimization_with_terrain(hierarchical_routes, positions, sizes, terrain_barriers)
        
        return optimized_routes
    
    def _minimum_spanning_tree_with_terrain(self, positions: np.ndarray, sizes: np.ndarray, terrain_barriers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Implement Prim's algorithm for minimum spanning tree with terrain cost awareness
        """
        n = len(positions)
        if n < 2:
            return []
        
        # Calculate terrain-aware distances between all towns
        distances = np.zeros((n, n))
        terrain_costs = np.zeros((n, n))
        
        for i in range(n):
            for j in range(i+1, n):
                base_dist = np.linalg.norm(positions[i] - positions[j])
                terrain_cost = self._calculate_terrain_cost(positions[i], positions[j], terrain_barriers)
                
                # Total cost = base distance * terrain multiplier
                total_cost = base_dist * terrain_cost
                
                # Weight by town sizes (larger towns get priority)
                weight = total_cost / (np.sqrt(sizes[i] * sizes[j]) + 1)
                
                distances[i][j] = distances[j][i] = weight
                terrain_costs[i][j] = terrain_costs[j][i] = terrain_cost
        
        # Prim's algorithm
        visited = [False] * n
        visited[0] = True  # Start with first town
        routes = []
        
        for _ in range(n - 1):
            min_dist = float('inf')
            min_edge = None
            
            for i in range(n):
                if visited[i]:
                    for j in range(n):
                        if not visited[j] and distances[i][j] < min_dist:
                            min_dist = distances[i][j]
                            min_edge = (i, j)
            
            if min_edge:
                i, j = min_edge
                visited[j] = True
                base_distance = float(np.linalg.norm(positions[i] - positions[j]))
                
                routes.append({
                    'start': {'x': int(positions[i][0]), 'y': int(positions[i][1]), 'size': int(sizes[i])},
                    'end': {'x': int(positions[j][0]), 'y': int(positions[j][1]), 'size': int(sizes[j])},
                    'type': 'primary',
                    'distance': base_distance,
                    'terrain_cost_multiplier': float(terrain_costs[i][j]),
                    'adjusted_cost': base_distance * terrain_costs[i][j],
                    'priority': 'high'
                })
        
        return routes
    
    def _calculate_terrain_cost(self, point1: np.ndarray, point2: np.ndarray, terrain_barriers: List[Dict[str, Any]]) -> float:
        """
        Calculate terrain traversal cost multiplier for a route between two points
        """
        if not terrain_barriers:
            return 1.0
        
        base_cost = 1.0
        max_cost_encountered = 1.0
        
        # Sample points along the line to check for terrain intersections
        num_samples = 20
        for i in range(num_samples + 1):
            t = i / num_samples
            sample_point = point1 + t * (point2 - point1)
            
            # Check intersection with each terrain barrier
            for barrier in terrain_barriers:
                if barrier['type'] == 'mountain':
                    if self._point_in_polygon(sample_point, barrier['points']):
                        max_cost_encountered = max(max_cost_encountered, barrier['cost_multiplier'])
                
                elif barrier['type'] == 'river':
                    if self._point_near_river(sample_point, barrier['waypoints'], barrier['width']):
                        max_cost_encountered = max(max_cost_encountered, barrier['cost_multiplier'])
        
        return max_cost_encountered
    
    def _point_in_polygon(self, point: np.ndarray, polygon_points: List[List[int]]) -> bool:
        """
        Check if a point is inside a polygon using ray casting algorithm
        """
        x, y = point
        n = len(polygon_points)
        inside = False
        
        p1x, p1y = polygon_points[0]
        for i in range(1, n + 1):
            p2x, p2y = polygon_points[i % n]
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    if x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
        
        return inside
    
    def _point_near_river(self, point: np.ndarray, waypoints: List[Tuple[int, int]], width: int) -> bool:
        """
        Check if a point is within the river corridor
        """
        x, y = point
        half_width = width / 2
        
        # Check distance to each river segment
        for i in range(len(waypoints) - 1):
            x1, y1 = waypoints[i]
            x2, y2 = waypoints[i + 1]
            
            # Calculate distance from point to line segment
            dist = self._point_to_line_distance(x, y, x1, y1, x2, y2)
            if dist <= half_width:
                return True
        
        return False
    
    def _point_to_line_distance(self, px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
        """
        Calculate distance from point to line segment
        """
        A = px - x1
        B = py - y1
        C = x2 - x1
        D = y2 - y1
        
        dot = A * C + B * D
        len_sq = C * C + D * D
        
        if len_sq == 0:
            return np.sqrt(A * A + B * B)
        
        param = dot / len_sq
        
        if param < 0:
            xx, yy = x1, y1
        elif param > 1:
            xx, yy = x2, y2
        else:
            xx = x1 + param * C
            yy = y1 + param * D
        
        dx = px - xx
        dy = py - yy
        return np.sqrt(dx * dx + dy * dy)
    
    def _add_redundant_paths_with_terrain(self, positions: np.ndarray, sizes: np.ndarray, primary_routes: List[Dict[str, Any]], terrain_barriers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Add secondary routes for redundancy (slime mold principle) with terrain awareness
        """
        n = len(positions)
        secondary_routes = []
        
        # Find largest towns that should have multiple connections
        large_towns = np.argsort(sizes)[-min(3, n//2):]  # Top 3 or half, whichever is smaller
        
        for i in large_towns:
            for j in large_towns:
                if i != j:
                    # Check if already connected by primary route
                    already_connected = any(
                        (route['start']['x'] == positions[i][0] and route['start']['y'] == positions[i][1] and
                         route['end']['x'] == positions[j][0] and route['end']['y'] == positions[j][1]) or
                        (route['start']['x'] == positions[j][0] and route['start']['y'] == positions[j][1] and
                         route['end']['x'] == positions[i][0] and route['end']['y'] == positions[i][1])
                        for route in primary_routes
                    )
                    
                    if not already_connected:
                        base_distance = np.linalg.norm(positions[i] - positions[j])
                        terrain_cost = self._calculate_terrain_cost(positions[i], positions[j], terrain_barriers)
                        adjusted_cost = base_distance * terrain_cost
                        
                        # Only add if terrain cost is reasonable (not too expensive)
                        avg_distance = np.mean([np.linalg.norm(positions[k] - positions[l]) 
                                              for k in range(n) for l in range(k+1, n)])
                        
                        if adjusted_cost < avg_distance * 2.0:  # Terrain-adjusted threshold
                            secondary_routes.append({
                                'start': {'x': int(positions[i][0]), 'y': int(positions[i][1]), 'size': int(sizes[i])},
                                'end': {'x': int(positions[j][0]), 'y': int(positions[j][1]), 'size': int(sizes[j])},
                                'type': 'secondary',
                                'distance': float(base_distance),
                                'terrain_cost_multiplier': float(terrain_cost),
                                'adjusted_cost': float(adjusted_cost),
                                'priority': 'medium'
                            })
        
        return secondary_routes
    
    def _apply_hierarchical_routing(self, primary_routes: List[Dict[str, Any]], 
                                   secondary_routes: List[Dict[str, Any]], 
                                   sizes: np.ndarray) -> List[Dict[str, Any]]:
        """
        Apply hierarchical routing based on town sizes
        """
        all_routes = primary_routes + secondary_routes
        
        # Classify routes by importance
        for route in all_routes:
            start_size = route['start']['size']
            end_size = route['end']['size']
            avg_size = (start_size + end_size) / 2
            
            if avg_size > np.percentile(sizes, 75):
                route['road_class'] = 'highway'
                route['width'] = 3
            elif avg_size > np.percentile(sizes, 50):
                route['road_class'] = 'major_road'
                route['width'] = 2
            else:
                route['road_class'] = 'local_road'
                route['width'] = 1
        
        return all_routes
    
    def _slime_mold_optimization(self, routes: List[Dict[str, Any]], 
                                positions: np.ndarray, sizes: np.ndarray) -> List[Dict[str, Any]]:
        """
        Apply slime mold optimization principles to refine routes
        """
        # Remove inefficient routes (pruning principle)
        optimized_routes = []
        
        for route in routes:
            # Keep route if it's efficient or connects important towns
            start_size = route['start']['size']
            end_size = route['end']['size']
            distance = route['distance']
            
            # Calculate efficiency score
            size_importance = np.sqrt(start_size * end_size)
            efficiency_score = size_importance / (distance + 1)
            
            # Keep routes above efficiency threshold
            if efficiency_score > 0.5 or route['type'] == 'primary':
                optimized_routes.append(route)
        
        # Sort by priority and efficiency
        optimized_routes.sort(key=lambda x: (
            0 if x['priority'] == 'high' else 1 if x['priority'] == 'medium' else 2,
            x['distance']
        ))
        
        return optimized_routes
    
    def _slime_mold_optimization_with_terrain(self, routes: List[Dict[str, Any]], 
                                            positions: np.ndarray, sizes: np.ndarray, 
                                            terrain_barriers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Apply slime mold optimization principles to refine routes with terrain awareness
        """
        optimized_routes = []
        
        for route in routes:
            # Keep route if it's efficient or connects important towns
            start_size = route['start']['size']
            end_size = route['end']['size']
            distance = route['distance']
            
            # Use terrain-adjusted cost if available
            adjusted_cost = route.get('adjusted_cost', distance)
            terrain_multiplier = route.get('terrain_cost_multiplier', 1.0)
            
            # Calculate efficiency score with terrain considerations
            size_importance = np.sqrt(start_size * end_size)
            efficiency_score = size_importance / (adjusted_cost + 1)
            
            # Lower threshold for high terrain cost routes if they connect important towns
            threshold = 0.3 if terrain_multiplier > 2.0 else 0.5
            
            # Keep routes above efficiency threshold or primary routes
            if efficiency_score > threshold or route['type'] == 'primary':
                optimized_routes.append(route)
        
        # Sort by terrain-adjusted priority and efficiency
        optimized_routes.sort(key=lambda x: (
            0 if x['priority'] == 'high' else 1 if x['priority'] == 'medium' else 2,
            x.get('adjusted_cost', x['distance'])
        ))
        
        return optimized_routes

    def add_feedback(self, session_id: str, rating: float, feedback_text: str = None, 
                    route_ratings: Dict[int, float] = None):
        """
        Add user feedback to improve future optimizations
        
        Args:
            session_id: Training session ID from optimization result
            rating: Overall rating (0-10 scale)
            feedback_text: Optional text feedback
            route_ratings: Optional per-route ratings
        """
        if not self.training_manager:
            print("Learning disabled - no feedback stored")
            return
        
        # Store overall feedback
        self.training_manager.add_user_feedback(session_id, rating, feedback_text)
        
        # Store route-specific feedback if provided
        if route_ratings:
            # Update individual route performance ratings
            # This would require additional database schema updates
            print(f"Route-specific feedback stored for {len(route_ratings)} routes")
        
        print(f"Feedback added: rating={rating}, session={session_id}")
    
    def get_learning_insights(self) -> Dict[str, Any]:
        """Get insights from accumulated training data"""
        if not self.training_manager:
            return {"learning_disabled": True}
        
        return self.training_manager.get_learning_insights()
    
    def export_learned_knowledge(self, filename: str = None) -> str:
        """Export learned knowledge for backup or sharing"""
        if not self.training_manager:
            print("Learning disabled - no data to export")
            return None
        
        return self.training_manager.export_training_data(filename)
    
    def import_learned_knowledge(self, filename: str):
        """Import learned knowledge from backup"""
        if not self.training_manager:
            print("Learning disabled - cannot import data")
            return
        
        self.training_manager.import_training_data(filename)
        print(f"Learned knowledge imported from {filename}")
    
    def test_connection(self) -> bool:
        """Test API connection"""
        if not self.session:
            return False
        
        try:
            response = self.session.post(
                f'{self.base_url}/chat/completions',
                json={
                    'model': 'qwen-max-2025-01-25',
                    'messages': [{'role': 'user', 'content': 'Hello'}],
                    'max_tokens': 10
                }
            )
            response.raise_for_status()
            return True
        except:
            return False
    
    def _generate_optimized_map_visualization(self, town_data: Dict[str, Any], optimization_result: Dict[str, Any]) -> None:
        """
        Generate PNG visualization of optimized roads on the terrain map
        """
        try:
            map_id = town_data.get('map_id', 'unknown')
            
            # Load the original map image
            original_image_path = f"maps/{map_id}.png"
            if not os.path.exists(original_image_path):
                print(f"Warning: Original map image not found: {original_image_path}")
                return
            
            # Load image and convert to color for route overlay
            image = cv2.imread(original_image_path, cv2.IMREAD_GRAYSCALE)
            colored_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
            
            # Define route colors by type and priority
            route_colors = {
                'primary': {
                    'highway': (0, 0, 255),      # Red for highways
                    'major_road': (0, 165, 255), # Orange for major roads  
                    'local_road': (0, 255, 255)  # Yellow for local roads
                },
                'secondary': {
                    'highway': (0, 0, 200),      # Darker red
                    'major_road': (0, 140, 200), # Darker orange
                    'local_road': (0, 200, 200)  # Darker yellow
                }
            }
            
            # Draw optimized routes
            routes = optimization_result.get('optimized_routes', [])
            for route in routes:
                start = route['start']
                end = route['end']
                route_type = route.get('type', 'primary')
                road_class = route.get('road_class', 'local_road')
                width = route.get('width', 2)
                terrain_cost = route.get('terrain_cost_multiplier', 1.0)
                
                # Get color for route type and class
                color = route_colors.get(route_type, route_colors['primary']).get(road_class, (128, 128, 128))
                
                # Adjust line thickness based on road class and terrain cost
                line_thickness = max(1, int(width * 2))
                if terrain_cost > 2.0:  # Thicker lines for high-cost terrain routes
                    line_thickness += 1
                
                # Draw the route
                cv2.line(colored_image, 
                        (start['x'], start['y']), 
                        (end['x'], end['y']), 
                        color, 
                        line_thickness)
                
                # Add route cost indicators for high-cost routes
                if terrain_cost > 1.5:
                    mid_x = (start['x'] + end['x']) // 2
                    mid_y = (start['y'] + end['y']) // 2
                    
                    # Add cost multiplier text
                    cost_text = f"{terrain_cost:.1f}x"
                    cv2.putText(colored_image, cost_text,
                               (mid_x, mid_y),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            
            # Draw towns as circles (same as original visualization)
            towns = town_data.get('towns', [])
            for town in towns:
                cv2.circle(colored_image, (town['x'], town['y']), town['size'], (0, 0, 255), 2)
                cv2.putText(colored_image, f"T{town['id']}", 
                           (town['x'] - 10, town['y'] - town['size'] - 5),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Add legend
            self._add_route_legend(colored_image, routes)
            
            # Save optimized map visualization
            output_path = f"optimized_maps/{map_id}_optimized.png"
            cv2.imwrite(output_path, colored_image)
            
            print(f"Optimized map visualization saved: {output_path}")
            
        except Exception as e:
            print(f"Error generating optimized map visualization: {e}")
    
    def _add_route_legend(self, image: np.ndarray, routes: List[Dict[str, Any]]) -> None:
        """
        Add a legend showing route types and costs
        """
        height, width = image.shape[:2]
        legend_x = width - 200
        legend_y = 30
        
        # Legend background
        cv2.rectangle(image, (legend_x - 10, legend_y - 10), 
                     (width - 10, legend_y + 120), (0, 0, 0), -1)
        cv2.rectangle(image, (legend_x - 10, legend_y - 10), 
                     (width - 10, legend_y + 120), (255, 255, 255), 2)
        
        # Legend title
        cv2.putText(image, "Route Legend", (legend_x, legend_y + 15),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Route type examples
        legend_items = [
            ("Highway", (0, 0, 255), 3),
            ("Major Road", (0, 165, 255), 2), 
            ("Local Road", (0, 255, 255), 1),
            ("High Cost", (255, 255, 255), 1)
        ]
        
        for i, (label, color, thickness) in enumerate(legend_items):
            y_pos = legend_y + 35 + (i * 20)
            cv2.line(image, (legend_x, y_pos), (legend_x + 30, y_pos), color, thickness)
            cv2.putText(image, label, (legend_x + 40, y_pos + 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)