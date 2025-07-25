#!/usr/bin/env python3
"""
Aerial Map Generator
Creates grayscale aerial maps with randomly placed non-overlapping black circles representing towns
"""

import cv2
import numpy as np
import random
import json
import os
from typing import List, Dict, Tuple, Any

class AerialMapGenerator:
    """
    Generates realistic aerial maps with towns represented as black circles
    Ensures no overlapping towns and provides data export capabilities
    """
    
    def __init__(self, width: int = 1000, height: int = 800):
        self.width = width
        self.height = height
        self.maps_folder = "maps"
        self.data_folder = "generated_maps"
        
        # Ensure directories exist
        os.makedirs(self.maps_folder, exist_ok=True)
        os.makedirs(self.data_folder, exist_ok=True)
        
        # Town size parameters
        self.min_town_size = 10
        self.max_town_size = 50
        self.min_distance_between_towns = 20  # Minimum distance to prevent overlap
        
        # Terrain barrier parameters
        self.mountain_cost_multiplier = 3.0  # Mountains are 3x more expensive to traverse
        self.river_cost_multiplier = 2.0     # Rivers are 2x more expensive to traverse
        self.terrain_barriers = []  # Will store mountains and rivers data
    
    def generate_aerial_map(self, num_towns: int = None, map_id: str = None) -> Dict[str, Any]:
        """
        Generate a complete aerial map with towns
        Returns map data and saves both image and data files
        """
        
        if num_towns is None:
            num_towns = random.randint(5, 15)  # Random number of towns
        
        if map_id is None:
            map_id = f"map_{random.randint(1000, 9999)}"
        
        # Create base grayscale aerial terrain
        aerial_image = self._create_base_terrain()
        
        # Generate terrain barriers (mountains and rivers)
        self._generate_terrain_barriers()
        
        # Draw terrain barriers on the map
        aerial_image = self._draw_terrain_barriers(aerial_image)
        
        # Generate non-overlapping towns
        towns = self._generate_towns(num_towns)
        
        # Draw towns on the map
        map_with_towns = self._draw_towns_on_map(aerial_image, towns)
        
        # Create map data structure
        map_data = {
            'map_id': map_id,
            'width': self.width,
            'height': self.height,
            'num_towns': len(towns),
            'towns': towns,
            'terrain_barriers': self.terrain_barriers,
            'mountain_cost_multiplier': self.mountain_cost_multiplier,
            'river_cost_multiplier': self.river_cost_multiplier,
            'image_path': f"{self.maps_folder}/{map_id}.png",
            'data_path': f"{self.data_folder}/{map_id}_data.json"
        }
        
        # Save image
        cv2.imwrite(map_data['image_path'], map_with_towns)
        
        # Save data
        with open(map_data['data_path'], 'w') as f:
            json.dump(map_data, f, indent=2)
        
        print(f"Generated map: {map_data['image_path']}")
        print(f"Map data: {map_data['data_path']}")
        print(f"Towns: {len(towns)}")
        
        return map_data
    
    def _create_base_terrain(self) -> np.ndarray:
        """
        Create realistic grayscale aerial terrain background
        """
        
        # Start with base gray level
        base_gray = random.randint(120, 180)
        image = np.full((self.height, self.width), base_gray, dtype=np.uint8)
        
        # Add terrain variation using Perlin-like noise
        for _ in range(5):
            # Random terrain patches
            patch_size = random.randint(50, 200)
            center_x = random.randint(patch_size, self.width - patch_size)
            center_y = random.randint(patch_size, self.height - patch_size)
            
            # Create gradient patch
            y, x = np.ogrid[:self.height, :self.width]
            distance = np.sqrt((x - center_x)**2 + (y - center_y)**2)
            
            # Add subtle terrain variation
            intensity_variation = random.randint(-30, 30)
            mask = distance < patch_size
            image[mask] = np.clip(image[mask] + intensity_variation * np.exp(-distance[mask] / (patch_size * 0.3)), 0, 255)
        
        # Add some texture noise
        noise = np.random.normal(0, 8, (self.height, self.width))
        image = np.clip(image + noise, 0, 255).astype(np.uint8)
        
        # Add some linear features (roads, rivers) - very subtle
        for _ in range(random.randint(1, 3)):
            start_x = random.randint(0, self.width)
            start_y = random.randint(0, self.height)
            end_x = random.randint(0, self.width)
            end_y = random.randint(0, self.height)
            
            # Draw subtle linear feature
            cv2.line(image, (start_x, start_y), (end_x, end_y), 
                    random.randint(100, 140), random.randint(1, 3))
        
        return image
    
    def _generate_terrain_barriers(self) -> None:
        """
        Generate terrain barriers: mountains (high cost) and rivers (medium cost)
        """
        self.terrain_barriers = []
        
        # Generate mountain ranges (1-3 mountain areas)
        num_mountain_ranges = random.randint(1, 3)
        for i in range(num_mountain_ranges):
            mountain = self._generate_mountain_range(i)
            if mountain:
                self.terrain_barriers.append(mountain)
        
        # Generate rivers (1-2 river systems)
        num_rivers = random.randint(1, 2)
        for i in range(num_rivers):
            river = self._generate_river_system(i)
            if river:
                self.terrain_barriers.append(river)
    
    def _generate_mountain_range(self, mountain_id: int) -> Dict[str, Any]:
        """
        Generate a mountain range as an irregular polygon
        """
        # Random center point for mountain range
        center_x = random.randint(100, self.width - 100)
        center_y = random.randint(100, self.height - 100)
        
        # Mountain range size
        base_radius = random.randint(80, 150)
        
        # Generate irregular mountain boundary
        num_points = random.randint(8, 12)
        points = []
        
        for i in range(num_points):
            angle = (2 * np.pi * i) / num_points
            # Add randomness to create irregular shape
            radius_variation = random.uniform(0.6, 1.4)
            radius = base_radius * radius_variation
            
            x = center_x + radius * np.cos(angle)
            y = center_y + radius * np.sin(angle)
            
            # Keep within bounds
            x = max(10, min(self.width - 10, x))
            y = max(10, min(self.height - 10, y))
            
            points.append([int(x), int(y)])
        
        return {
            'id': mountain_id,
            'type': 'mountain',
            'center': {'x': center_x, 'y': center_y},
            'points': points,
            'base_radius': base_radius,
            'cost_multiplier': self.mountain_cost_multiplier,
            'traversable': True
        }
    
    def _generate_river_system(self, river_id: int) -> Dict[str, Any]:
        """
        Generate a river system as a curved path
        """
        # Random start and end points (prefer edges for realistic flow)
        edge_choice = random.randint(0, 3)
        
        if edge_choice == 0:  # Start from top edge
            start_x = random.randint(50, self.width - 50)
            start_y = 10
            end_x = random.randint(50, self.width - 50)
            end_y = self.height - 10
        elif edge_choice == 1:  # Start from left edge
            start_x = 10
            start_y = random.randint(50, self.height - 50)
            end_x = self.width - 10
            end_y = random.randint(50, self.height - 50)
        elif edge_choice == 2:  # Start from bottom edge
            start_x = random.randint(50, self.width - 50)
            start_y = self.height - 10
            end_x = random.randint(50, self.width - 50)
            end_y = 10
        else:  # Start from right edge
            start_x = self.width - 10
            start_y = random.randint(50, self.height - 50)
            end_x = 10
            end_y = random.randint(50, self.height - 50)
        
        # Generate curved river path with multiple waypoints
        num_waypoints = random.randint(3, 6)
        waypoints = [(start_x, start_y)]
        
        for i in range(1, num_waypoints):
            # Interpolate between start and end with random deviation
            t = i / num_waypoints
            base_x = start_x + t * (end_x - start_x)
            base_y = start_y + t * (end_y - start_y)
            
            # Add curvature
            deviation = random.randint(-100, 100)
            perpendicular_angle = np.arctan2(end_y - start_y, end_x - start_x) + np.pi/2
            
            curve_x = base_x + deviation * np.cos(perpendicular_angle)
            curve_y = base_y + deviation * np.sin(perpendicular_angle)
            
            # Keep within bounds
            curve_x = max(10, min(self.width - 10, curve_x))
            curve_y = max(10, min(self.height - 10, curve_y))
            
            waypoints.append((int(curve_x), int(curve_y)))
        
        waypoints.append((end_x, end_y))
        
        return {
            'id': river_id,
            'type': 'river',
            'waypoints': waypoints,
            'width': random.randint(8, 15),
            'cost_multiplier': self.river_cost_multiplier,
            'traversable': True
        }
    
    def _draw_terrain_barriers(self, image: np.ndarray) -> np.ndarray:
        """
        Draw terrain barriers (mountains and rivers) on the aerial map
        """
        for barrier in self.terrain_barriers:
            if barrier['type'] == 'mountain':
                # Draw mountain as filled polygon with darker gray
                points = np.array(barrier['points'], np.int32)
                mountain_color = random.randint(60, 100)  # Darker than base terrain
                cv2.fillPoly(image, [points], mountain_color)
                
                # Add mountain texture with random noise
                mask = np.zeros(image.shape, dtype=np.uint8)
                cv2.fillPoly(mask, [points], 255)
                noise = np.random.normal(0, 15, image.shape)
                mountain_pixels = mask == 255
                image[mountain_pixels] = np.clip(image[mountain_pixels] + noise[mountain_pixels], 0, 255)
                
            elif barrier['type'] == 'river':
                # Draw river as connected line segments
                waypoints = barrier['waypoints']
                width = barrier['width']
                river_color = random.randint(40, 80)  # Dark blue-gray for water
                
                for i in range(len(waypoints) - 1):
                    cv2.line(image, waypoints[i], waypoints[i + 1], river_color, width)
                
                # Add river banks (slightly lighter)
                bank_color = min(255, river_color + 20)
                for i in range(len(waypoints) - 1):
                    cv2.line(image, waypoints[i], waypoints[i + 1], bank_color, width + 4)
                    cv2.line(image, waypoints[i], waypoints[i + 1], river_color, width)
        
        return image
    
    def _generate_towns(self, num_towns: int) -> List[Dict[str, Any]]:
        """
        Generate non-overlapping towns with random sizes
        """
        
        towns = []
        max_attempts = num_towns * 50  # Prevent infinite loops
        attempts = 0
        
        while len(towns) < num_towns and attempts < max_attempts:
            attempts += 1
            
            # Random town properties
            size = random.randint(self.min_town_size, self.max_town_size)
            x = random.randint(size + 10, self.width - size - 10)
            y = random.randint(size + 10, self.height - size - 10)
            
            # Check for overlaps with existing towns
            overlap = False
            for existing_town in towns:
                distance = np.sqrt((x - existing_town['x'])**2 + (y - existing_town['y'])**2)
                min_distance = size + existing_town['size'] + self.min_distance_between_towns
                
                if distance < min_distance:
                    overlap = True
                    break
            
            if not overlap:
                town = {
                    'id': len(towns),
                    'x': x,
                    'y': y,
                    'size': size,
                    'radius': size,
                    'population_estimate': size * size * 100  # Rough population estimate
                }
                towns.append(town)
        
        return towns
    
    def _draw_towns_on_map(self, aerial_image: np.ndarray, towns: List[Dict[str, Any]]) -> np.ndarray:
        """
        Draw towns as black circles on the aerial map
        """
        
        # Copy the aerial image
        map_with_towns = aerial_image.copy()
        
        # Draw each town as a black circle
        for town in towns:
            cv2.circle(map_with_towns, (town['x'], town['y']), town['radius'], 0, -1)  # Black filled circle
            
            # Add subtle border for visibility
            cv2.circle(map_with_towns, (town['x'], town['y']), town['radius'] + 1, 50, 1)
        
        return map_with_towns
    
    def generate_batch_maps(self, count: int = 10, min_towns: int = 5, max_towns: int = 15) -> List[Dict[str, Any]]:
        """
        Generate multiple maps for training/testing
        """
        
        maps = []
        
        for i in range(count):
            num_towns = random.randint(min_towns, max_towns)
            map_id = f"batch_{i:03d}"
            
            map_data = self.generate_aerial_map(num_towns, map_id)
            maps.append(map_data)
        
        # Save batch summary
        batch_summary = {
            'batch_size': count,
            'maps': [{'map_id': m['map_id'], 'num_towns': m['num_towns'], 
                     'image_path': m['image_path']} for m in maps],
            'total_towns': sum(m['num_towns'] for m in maps)
        }
        
        with open(f"{self.data_folder}/batch_summary.json", 'w') as f:
            json.dump(batch_summary, f, indent=2)
        
        print(f"Generated {count} maps with {batch_summary['total_towns']} total towns")
        
        return maps
    
    def load_map_data(self, map_id: str) -> Dict[str, Any]:
        """
        Load previously generated map data
        """
        
        data_path = f"{self.data_folder}/{map_id}_data.json"
        
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Map data not found: {data_path}")
        
        with open(data_path, 'r') as f:
            return json.load(f)
    
    def get_all_maps(self) -> List[str]:
        """
        Get list of all generated map IDs
        """
        
        if not os.path.exists(self.data_folder):
            return []
        
        map_ids = []
        for file in os.listdir(self.data_folder):
            if file.endswith('_data.json'):
                map_id = file.replace('_data.json', '')
                map_ids.append(map_id)
        
        return map_ids
    
    def visualize_map_data(self, map_id: str) -> None:
        """
        Display map with data overlay for debugging
        """
        
        map_data = self.load_map_data(map_id)
        
        # Load the image
        image_path = map_data['image_path']
        if not os.path.exists(image_path):
            print(f"Image not found: {image_path}")
            return
        
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        
        # Create colored version for visualization
        colored_image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        
        # Draw terrain barriers information
        for barrier in map_data.get('terrain_barriers', []):
            if barrier['type'] == 'mountain':
                # Draw mountain outline in brown
                points = np.array(barrier['points'], np.int32)
                cv2.polylines(colored_image, [points], True, (0, 100, 150), 3)  # Brown outline
                
                # Add mountain label
                center = barrier['center']
                cv2.putText(colored_image, f"M{barrier['id']}", 
                           (center['x'] - 15, center['y']),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)  # Yellow text
                           
            elif barrier['type'] == 'river':
                # Draw river path in blue
                waypoints = barrier['waypoints']
                for i in range(len(waypoints) - 1):
                    cv2.line(colored_image, waypoints[i], waypoints[i + 1], (255, 100, 0), 3)  # Blue line
                
                # Add river label at midpoint
                mid_idx = len(waypoints) // 2
                mid_point = waypoints[mid_idx]
                cv2.putText(colored_image, f"R{barrier['id']}", 
                           (mid_point[0] - 15, mid_point[1] - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)  # Cyan text

        # Draw town information
        for town in map_data['towns']:
            # Draw town circle in red
            cv2.circle(colored_image, (town['x'], town['y']), town['radius'], (0, 0, 255), 2)
            
            # Add town ID text
            cv2.putText(colored_image, f"T{town['id']}", 
                       (town['x'] - 10, town['y'] - town['radius'] - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Save visualization
        viz_path = f"{self.maps_folder}/{map_id}_visualization.png"
        cv2.imwrite(viz_path, colored_image)
        print(f"Visualization saved: {viz_path}")

def main():
    """
    Demo of the aerial map generator
    """
    
    print("Aerial Map Generator Demo")
    print("=" * 40)
    
    generator = AerialMapGenerator()
    
    # Generate a single map
    print("Generating single map...")
    map_data = generator.generate_aerial_map(num_towns=8, map_id="demo_map")
    
    # Create visualization
    generator.visualize_map_data("demo_map")
    
    # Generate batch of maps
    print("\nGenerating batch of maps...")
    batch_maps = generator.generate_batch_maps(count=5, min_towns=6, max_towns=12)
    
    print(f"\nGenerated {len(batch_maps)} maps total")
    print("Available maps:", generator.get_all_maps())

if __name__ == "__main__":
    main()