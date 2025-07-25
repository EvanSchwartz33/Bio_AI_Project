# Folder Organization (Legacy Documentation)

**NOTE: This file documents the previous folder organization. For current project structure, see README.md**

This document describes the organized folder structure for the bio-inspired infrastructure optimization project (pre-refactoring).

## Directory Structure

```
python/
├── maps/                           # PNG image files
│   ├── terrain_test.png           # Generated map images
│   ├── terrain_test_visualization.png  # Visualization overlays
│   └── *.png                      # All map images
│
├── generated_maps/                 # JSON data files for maps
│   ├── terrain_test_data.json     # Map metadata and town/barrier data
│   └── *_data.json               # All map data files
│
├── optimized_maps/                 # PNG optimization visualizations
│   ├── terrain_test_optimized.png # Optimized route overlays with legend
│   ├── *_road_overlay.png         # Road overlay visualizations
│   └── *_comparison.png           # Before/after comparisons
│
├── optimization_results/           # JSON optimization data
│   ├── terrain_test_results.json  # Test results with route analysis
│   ├── comprehensive_terrain_results.json  # Comprehensive demo results
│   └── *_optimization_results.json # AI optimization outputs
│
├── training_data/                  # Learning system exports
│   └── *.json                     # Training data backups
│
└── config/                        # Configuration files
    └── requirements.txt           # Python dependencies
```

## File Types by Folder

### `/maps/` - Visual Outputs
- **Generated Maps**: `*_test.png`, `*_demo_*.png`
- **Visualizations**: `*_visualization.png` (with colored overlays)
- **Training Maps**: `training_map_*.png`

### `/generated_maps/` - Map Data
- **Map Metadata**: Town locations, sizes, barrier data
- **Terrain Information**: Mountain polygons, river waypoints
- **Cost Parameters**: Traversal cost multipliers

### `/optimized_maps/` - Visual Optimization Results
- **Optimized Route PNG**: Color-coded road networks with legend
- **Cost Indicators**: Terrain cost multipliers shown on routes
- **Route Classifications**: Highway/Major/Local road visualization
- **Interactive Legends**: Route type and cost explanations

### `/optimization_results/` - JSON Analysis Data
- **Route Data**: Detailed route information and costs
- **Performance Metrics**: Efficiency and terrain impact analysis
- **Algorithm Results**: AI optimization decisions and rationale
- **Statistical Summaries**: Cost breakdowns and route comparisons

### `/training_data/` - Learning System
- **Exported Knowledge**: Learned optimization patterns
- **User Feedback**: Historical performance ratings
- **Best Practices**: Successful solution templates

## Usage Examples

```python
# Generate map (saves to correct folders automatically)
generator = AerialMapGenerator()
map_data = generator.generate_aerial_map(8, "example_map")
# Creates: maps/example_map.png, generated_maps/example_map_data.json

# Optimize routes (saves results to optimized_maps/)
optimizer = MicrobiologicalQwenWrapper()
result = optimizer.optimize_road_network(map_data)

# Visualization (saves to maps/)
generator.visualize_map_data("example_map")
# Creates: maps/example_map_visualization.png

# Optimization with visual output (automatic)
result = optimizer.optimize_road_network(map_data)
# Creates: optimized_maps/example_map_optimized.png (automatic)
# Creates: optimization_results/example_map_results.json (when saved)
```

## Key Features

✅ **Automatic Organization**: All outputs go to appropriate folders
✅ **Consistent Naming**: Files follow predictable naming patterns  
✅ **Logical Separation**: PNG images and JSON data are properly separated
✅ **Visual & Data Split**: Optimization visuals (PNG) separate from analysis data (JSON)
✅ **Easy Navigation**: Clear folder purposes and contents
✅ **Backup Friendly**: Each folder can be backed up independently
✅ **Route Visualization**: Optimized maps automatically include legends and cost indicators