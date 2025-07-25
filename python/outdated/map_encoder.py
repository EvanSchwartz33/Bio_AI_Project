#!/usr/bin/env python3
"""
Map Encoder
Converts aerial maps with towns into structured data for AI processing
"""

import cv2
import numpy as np
import json
import base64
from typing import Dict, List, Any, Tuple
import os

class MapEncoder:
    """
    Encodes aerial maps into various data formats for AI processing
    Extracts town information, spatial relationships, and map features
    """
    
    def __init__(self):
        self.maps_folder = "maps"
        self.data_folder = "generated_maps"
    
    def encode_map_to_data(self, map_id: str) -> Dict[str, Any]:
        """
        Convert a map to comprehensive data structure for AI processing
        """
        
        # Load map data
        data_path = f"{self.data_folder}/{map_id}_data.json"
        with open(data_path, 'r') as f:
            map_data = json.load(f)
        
        # Load image
        image_path = map_data['image_path']
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        
        if image is None:
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        # Extract comprehensive data
        encoded_data = {
            'map_id': map_id,
            'image_dimensions': {'width': map_data['width'], 'height': map_data['height']},
            'town_data': self._encode_towns(map_data['towns']),
            'spatial_relationships': self._analyze_spatial_relationships(map_data['towns']),
            'distance_matrix': self._create_distance_matrix(map_data['towns']),
            'clustering_analysis': self._analyze_clustering(map_data['towns']),
            'optimization_targets': self._define_optimization_targets(map_data['towns']),
            'image_features': self._extract_image_features(image),
            'base64_image': self._encode_image_base64(image),
            'terrain_analysis': self._analyze_terrain(image, map_data['towns'])
        }
        
        return encoded_data
    
    def _encode_towns(self, towns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Encode town information in structured format
        """
        
        town_data = {
            'count': len(towns),
            'towns': [],
            'size_distribution': {},
            'position_bounds': {}
        }
        
        sizes = [town['size'] for town in towns]
        positions_x = [town['x'] for town in towns]
        positions_y = [town['y'] for town in towns]
        
        # Process each town
        for town in towns:
            encoded_town = {
                'id': town['id'],
                'position': {'x': town['x'], 'y': town['y']},
                'size': town['size'],
                'radius': town['radius'],
                'population_estimate': town.get('population_estimate', town['size'] * town['size'] * 100),
                'importance_score': self._calculate_town_importance(town, towns)
            }
            town_data['towns'].append(encoded_town)
        
        # Statistical analysis
        town_data['size_distribution'] = {
            'min': min(sizes),
            'max': max(sizes),
            'mean': np.mean(sizes),
            'std': np.std(sizes),
            'median': np.median(sizes)
        }
        
        town_data['position_bounds'] = {
            'x_min': min(positions_x),
            'x_max': max(positions_x),
            'y_min': min(positions_y),
            'y_max': max(positions_y),
            'center_x': np.mean(positions_x),
            'center_y': np.mean(positions_y)
        }
        
        return town_data
    
    def _calculate_town_importance(self, town: Dict[str, Any], all_towns: List[Dict[str, Any]]) -> float:
        """
        Calculate importance score based on size and position
        """
        
        # Base importance from size
        size_score = town['size'] / max(t['size'] for t in all_towns)
        
        # Centrality score (distance from map center and other towns)
        distances_to_others = []
        for other_town in all_towns:
            if other_town['id'] != town['id']:
                dist = np.sqrt((town['x'] - other_town['x'])**2 + (town['y'] - other_town['y'])**2)
                distances_to_others.append(dist)
        
        centrality_score = 1.0 / (np.mean(distances_to_others) + 1) if distances_to_others else 0.5
        
        # Combined importance
        importance = 0.7 * size_score + 0.3 * centrality_score
        
        return float(importance)
    
    def _analyze_spatial_relationships(self, towns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze spatial relationships between towns
        """
        
        relationships = {
            'nearest_neighbors': {},
            'town_clusters': [],
            'isolation_scores': {},
            'connectivity_potential': {}
        }
        
        # Calculate nearest neighbors
        for town in towns:
            distances = []
            for other_town in towns:
                if other_town['id'] != town['id']:
                    dist = np.sqrt((town['x'] - other_town['x'])**2 + (town['y'] - other_town['y'])**2)
                    distances.append({'town_id': other_town['id'], 'distance': dist})
            
            distances.sort(key=lambda x: x['distance'])
            relationships['nearest_neighbors'][town['id']] = distances[:3]  # Top 3 nearest
            
            # Isolation score (average distance to nearest 3 neighbors)
            avg_distance = np.mean([d['distance'] for d in distances[:3]])
            relationships['isolation_scores'][town['id']] = float(avg_distance)
        
        # Identify clusters using simple proximity
        relationships['town_clusters'] = self._identify_clusters(towns)
        
        return relationships
    
    def _identify_clusters(self, towns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Identify town clusters using distance-based grouping
        """
        
        if len(towns) < 2:
            return []
        
        # Calculate average town size for clustering threshold
        avg_size = np.mean([town['size'] for town in towns])
        cluster_threshold = avg_size * 4  # Towns within 4x average size are considered clustered
        
        clusters = []
        visited = set()
        
        for town in towns:
            if town['id'] in visited:
                continue
            
            # Start new cluster
            cluster = {'towns': [town['id']], 'center': {'x': town['x'], 'y': town['y']}}
            visited.add(town['id'])
            
            # Find nearby towns
            for other_town in towns:
                if other_town['id'] not in visited:
                    distance = np.sqrt((town['x'] - other_town['x'])**2 + (town['y'] - other_town['y'])**2)
                    if distance <= cluster_threshold:
                        cluster['towns'].append(other_town['id'])
                        visited.add(other_town['id'])
            
            # Calculate cluster center
            if len(cluster['towns']) > 1:
                cluster_towns = [t for t in towns if t['id'] in cluster['towns']]
                cluster['center']['x'] = np.mean([t['x'] for t in cluster_towns])
                cluster['center']['y'] = np.mean([t['y'] for t in cluster_towns])
            
            cluster['size'] = len(cluster['towns'])
            clusters.append(cluster)
        
        return clusters
    
    def _create_distance_matrix(self, towns: List[Dict[str, Any]]) -> List[List[float]]:
        """
        Create distance matrix between all towns
        """
        
        n = len(towns)
        matrix = [[0.0 for _ in range(n)] for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    dist = np.sqrt((towns[i]['x'] - towns[j]['x'])**2 + (towns[i]['y'] - towns[j]['y'])**2)
                    matrix[i][j] = float(dist)
        
        return matrix
    
    def _analyze_clustering(self, towns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Perform clustering analysis for optimization guidance
        """
        
        positions = np.array([[town['x'], town['y']] for town in towns])
        sizes = np.array([town['size'] for town in towns])
        
        clustering_data = {
            'convex_hull_area': 0.0,
            'density_score': 0.0,
            'dispersion_score': 0.0,
            'size_correlation_with_position': {}
        }
        
        if len(towns) >= 3:
            # Calculate convex hull area (simplified without scipy)
            try:
                # Simple bounding box area as approximation
                x_coords = positions[:, 0]
                y_coords = positions[:, 1]
                width = np.max(x_coords) - np.min(x_coords)
                height = np.max(y_coords) - np.min(y_coords)
                clustering_data['convex_hull_area'] = float(width * height)
            except:
                clustering_data['convex_hull_area'] = 0.0
        
        # Density score (towns per unit area)
        if clustering_data['convex_hull_area'] > 0:
            clustering_data['density_score'] = len(towns) / clustering_data['convex_hull_area']
        
        # Dispersion score (standard deviation of positions)
        clustering_data['dispersion_score'] = float(np.std(positions))
        
        return clustering_data
    
    def _define_optimization_targets(self, towns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Define optimization targets for road network planning
        """
        
        targets = {
            'connectivity_requirements': {
                'all_towns_connected': True,
                'redundant_paths_for_large_towns': True,
                'minimize_total_road_length': True,
                'maximize_network_efficiency': True
            },
            'prioritization': {
                'large_towns_priority': [town['id'] for town in sorted(towns, key=lambda x: x['size'], reverse=True)[:3]],
                'central_towns_priority': [],
                'cluster_connection_priority': []
            },
            'constraints': {
                'max_road_segments': len(towns) * 2,  # Reasonable upper bound
                'min_road_segments': len(towns) - 1,  # Minimum for connectivity
                'preferred_road_length_range': {
                    'min': 50,
                    'max': 200
                }
            }
        }
        
        return targets
    
    def _extract_image_features(self, image: np.ndarray) -> Dict[str, Any]:
        """
        Extract features from the grayscale image
        """
        
        features = {
            'dimensions': {'width': image.shape[1], 'height': image.shape[0]},
            'intensity_stats': {
                'mean': float(np.mean(image)),
                'std': float(np.std(image)),
                'min': int(np.min(image)),
                'max': int(np.max(image))
            },
            'histogram': np.histogram(image, bins=16)[0].tolist(),
            'texture_features': self._calculate_texture_features(image)
        }
        
        return features
    
    def _calculate_texture_features(self, image: np.ndarray) -> Dict[str, float]:
        """
        Calculate basic texture features
        """
        
        # Simple texture measures using gradients
        grad_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
        grad_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
        
        gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
        
        return {
            'gradient_mean': float(np.mean(gradient_magnitude)),
            'gradient_std': float(np.std(gradient_magnitude)),
            'edge_density': float(np.sum(gradient_magnitude > 30) / (image.shape[0] * image.shape[1]))
        }
    
    def _encode_image_base64(self, image: np.ndarray) -> str:
        """
        Encode image as base64 for AI processing
        """
        
        # Encode image to PNG format in memory
        _, buffer = cv2.imencode('.png', image)
        base64_image = base64.b64encode(buffer).decode('utf-8')
        
        return base64_image
    
    def _analyze_terrain(self, image: np.ndarray, towns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze terrain characteristics around towns
        """
        
        terrain_analysis = {
            'town_terrain_scores': {},
            'terrain_difficulty_map': [],
            'optimal_route_zones': []
        }
        
        # Analyze terrain around each town
        for town in towns:
            x, y = town['x'], town['y']
            radius = town['radius'] + 20  # Analysis area around town
            
            # Extract region around town
            x1, y1 = max(0, x - radius), max(0, y - radius)
            x2, y2 = min(image.shape[1], x + radius), min(image.shape[0], y + radius)
            
            region = image[y1:y2, x1:x2]
            
            if region.size > 0:
                terrain_score = {
                    'mean_intensity': float(np.mean(region)),
                    'intensity_variation': float(np.std(region)),
                    'terrain_type': self._classify_terrain_type(np.mean(region))
                }
                terrain_analysis['town_terrain_scores'][town['id']] = terrain_score
        
        return terrain_analysis
    
    def _classify_terrain_type(self, mean_intensity: float) -> str:
        """
        Classify terrain type based on intensity
        """
        
        if mean_intensity < 100:
            return "dark_terrain"
        elif mean_intensity < 140:
            return "medium_terrain"
        else:
            return "light_terrain"
    
    def save_encoded_data(self, map_id: str, encoded_data: Dict[str, Any]) -> str:
        """
        Save encoded data to file
        """
        
        output_path = f"{self.data_folder}/{map_id}_encoded.json"
        
        with open(output_path, 'w') as f:
            json.dump(encoded_data, f, indent=2)
        
        print(f"Encoded data saved: {output_path}")
        return output_path
    
    def load_encoded_data(self, map_id: str) -> Dict[str, Any]:
        """
        Load encoded data from file
        """
        
        encoded_path = f"{self.data_folder}/{map_id}_encoded.json"
        
        if not os.path.exists(encoded_path):
            raise FileNotFoundError(f"Encoded data not found: {encoded_path}")
        
        with open(encoded_path, 'r') as f:
            return json.load(f)

def main():
    """
    Demo of the map encoder
    """
    
    print("Map Encoder Demo")
    print("=" * 30)
    
    encoder = MapEncoder()
    
    # Check for available maps
    from aerial_map_generator import AerialMapGenerator
    generator = AerialMapGenerator()
    available_maps = generator.get_all_maps()
    
    if not available_maps:
        print("No maps found. Generating a demo map...")
        map_data = generator.generate_aerial_map(num_towns=6, map_id="encoder_demo")
        map_id = "encoder_demo"
    else:
        map_id = available_maps[0]
        print(f"Using existing map: {map_id}")
    
    # Encode the map
    print(f"Encoding map: {map_id}")
    encoded_data = encoder.encode_map_to_data(map_id)
    
    # Save encoded data
    encoder.save_encoded_data(map_id, encoded_data)
    
    # Display summary
    print(f"\nEncoding Summary:")
    print(f"Towns: {encoded_data['town_data']['count']}")
    print(f"Clusters: {len(encoded_data['spatial_relationships']['town_clusters'])}")
    print(f"Image size: {encoded_data['image_dimensions']['width']}x{encoded_data['image_dimensions']['height']}")
    print(f"Base64 image length: {len(encoded_data['base64_image'])} characters")

if __name__ == "__main__":
    main()