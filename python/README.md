# Bio-Inspired Infrastructure Optimization

A comprehensive system that uses **Physarum polycephalum** (slime mold) pathfinding principles to optimize infrastructure planning, specifically focusing on road network optimization with terrain awareness.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Core Components](#core-components)
- [Usage Examples](#usage-examples)
- [API Configuration](#api-configuration)
- [Testing](#testing)
- [Contributing](#contributing)

## Overview

This project creates AI wrappers for Qwen AI, specifically designed to apply bio-inspired algorithms to real-world infrastructure planning problems. The system generates realistic aerial maps with terrain barriers (mountains and rivers) and uses microbiological principles to optimize road networks.

### Key Principles

The system implements 8 core Physarum polycephalum principles:

1. **Efficiency**: Minimize total path length while maintaining connectivity
2. **Redundancy**: Create multiple paths for fault tolerance  
3. **Adaptation**: Respond to environmental constraints and obstacles
4. **Optimization**: Balance efficiency with robustness
5. **Hierarchy**: Establish primary and secondary route networks
6. **Exploration**: Balance known paths vs new route discovery
7. **Reinforcement**: Strengthen successful pathways over time
8. **Pruning**: Eliminate inefficient connections

## Features

- **Terrain-Aware Map Generation**: Creates realistic aerial maps with mountains (3x cost) and rivers (2x cost)
- **Bio-Inspired Optimization**: Uses slime mold algorithms for intelligent pathfinding
- **AI Integration**: Leverages Qwen AI for advanced analysis (with computational fallback)
- **Visual Feedback**: Generates optimized route visualizations with legends and cost indicators
- **Learning System**: Persistent training data collection and improvement over time
- **Modular Architecture**: Clean separation of concerns with proper import structure

## Installation

### Prerequisites

- Python 3.8 or higher
- Node.js 18+ (for potential future JavaScript components)

### Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd bio_ai_project/python
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API** (optional - system works without AI):
   ```bash
   # Create .env file
   echo "QWEN_API_KEY=your_actual_api_key" > .env
   echo "QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1" >> .env
   ```

4. **Install package** (development mode):
   ```bash
   pip install -e .
   ```

## Quick Start

### Command Line Interface

```bash
# Run complete demonstration
bio-optimize

# Run learning system demo
bio-learn

# Run terrain barriers demo
bio-terrain

# Quick single map test
python -c "from demos.main_demo import quick_demo; quick_demo()"
```

### Python API

```python
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.map_generation.aerial_map_generator import AerialMapGenerator
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper

# Generate a map with terrain barriers
generator = AerialMapGenerator()
map_data = generator.generate_aerial_map(num_towns=8, map_id="example")

# Optimize with bio-inspired algorithms
optimizer = MicrobiologicalQwenWrapper()
result = optimizer.optimize_road_network(map_data)

print(f"Generated {len(result['optimized_routes'])} optimized routes")
```

## Project Structure

```
python/
├── src/                              # Source code
│   ├── map_generation/              # Map creation and encoding
│   │   ├── aerial_map_generator.py  # Terrain and town generation
│   │   └── map_encoder.py           # Data encoding for AI
│   ├── ai_wrappers/                 # AI integration
│   │   ├── qwen_microbiological_wrapper.py  # Main AI wrapper
│   │   └── test_qwen_api.py         # API connectivity tests
│   ├── bio_optimization/            # Optimization algorithms
│   │   └── road_overlay_optimizer.py # Route optimization and visualization
│   └── data_management/             # Learning and data storage
│       ├── training_data_manager.py # Persistent learning system
│       └── training_analysis_tools.py # Data analysis utilities
├── demos/                           # Demonstration scripts
│   ├── main_demo.py                 # Complete system demo
│   ├── learning_demo.py             # Learning system demo
│   └── comprehensive_terrain_demo.py # Terrain barriers demo
├── tests/                           # Test files
│   └── test_terrain_barriers.py     # Terrain system tests
├── utils/                           # Utility scripts
│   ├── generate_batch_maps.py       # Batch map generation
│   ├── optimize_batch_maps.py       # Batch optimization
│   └── quick_map_generator.py       # Quick map creation
├── data/                            # Generated data (created at runtime)
│   ├── maps/                        # PNG map images
│   ├── generated_maps/              # JSON map data
│   ├── optimized_maps/              # PNG optimization visualizations
│   ├── optimization_results/        # JSON optimization results
│   └── training_data/               # Learning system exports
├── setup.py                         # Package setup
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Core Components

### Map Generation
- **AerialMapGenerator**: Creates grayscale aerial maps with towns and terrain barriers
- **MapEncoder**: Encodes maps into structured data for AI processing

### AI Integration  
- **MicrobiologicalQwenWrapper**: Main AI wrapper implementing slime mold principles
- Supports both AI-powered and computational fallback modes

### Optimization
- **RoadOverlayOptimizer**: Generates optimized road networks with visual overlays
- Implements terrain-aware pathfinding with cost analysis

### Data Management
- **TrainingDataManager**: Persistent learning system with SQLite storage
- **TrainingAnalysisTools**: Data analysis and insight generation

## Usage Examples

### Basic Map Generation

```python
from src.map_generation.aerial_map_generator import AerialMapGenerator

generator = AerialMapGenerator(width=1000, height=800)
map_data = generator.generate_aerial_map(num_towns=6, map_id="test_map")

# Creates:
# - maps/test_map.png (grayscale aerial map)
# - generated_maps/test_map_data.json (map metadata)
```

### Terrain-Aware Optimization

```python
from src.ai_wrappers.qwen_microbiological_wrapper import MicrobiologicalQwenWrapper

optimizer = MicrobiologicalQwenWrapper()
result = optimizer.optimize_road_network(map_data)

# Automatically creates:
# - optimized_maps/test_map_optimized.png (route visualization)

# Analyze results
for route in result['optimized_routes']:
    terrain_cost = route.get('terrain_cost_multiplier', 1.0)
    print(f"Route: {route['distance']:.1f}km, Cost: {terrain_cost}x")
```

### Learning System

```python
from src.data_management.training_data_manager import TrainingDataManager

# Enable learning
optimizer = MicrobiologicalQwenWrapper(enable_learning=True)
result = optimizer.optimize_road_network(map_data)

# Add user feedback
session_id = result['training_session_id']
optimizer.add_feedback(session_id, rating=8.5, feedback_text="Excellent connectivity")

# Get insights
insights = optimizer.get_learning_insights()
print(f"Average rating: {insights['average_rating']:.2f}/10")
```

### Batch Processing

```python
from utils.generate_batch_maps import generate_batch_maps
from utils.optimize_batch_maps import optimize_batch_maps

# Generate multiple maps
generate_batch_maps(count=10, min_towns=5, max_towns=12)

# Optimize all generated maps
optimize_batch_maps()
```

## API Configuration

### Qwen AI Setup (Optional)

1. **Get API Key**: Visit [Alibaba Cloud Model Studio](https://dashscope.console.aliyun.com/)
2. **Configure Environment**:
   ```bash
   export QWEN_API_KEY=your_actual_api_key
   export QWEN_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
   ```
3. **Test Connection**:
   ```bash
   python src/ai_wrappers/test_qwen_api.py
   ```

### Fallback Mode

The system works without AI configuration using computational algorithms:
```python
# Will automatically use computational fallback
optimizer = MicrobiologicalQwenWrapper()  # No API key needed
result = optimizer.optimize_road_network(map_data)
```

## Testing

### Run Tests

```bash
# Test terrain barriers system
python tests/test_terrain_barriers.py

# Test API connectivity (requires QWEN_API_KEY)
python src/ai_wrappers/test_qwen_api.py

# Run comprehensive demo
python demos/comprehensive_terrain_demo.py
```

### Expected Output

```
Testing Terrain Barriers Implementation
==================================================

1. Generating map with terrain barriers...
SUCCESS: Generated 8 towns with 3 terrain barriers

2. Optimizing with terrain awareness...
SUCCESS: Generated 7 optimized routes

3. Route Analysis:
Route 1: primary - highway (245.3 units, terrain cost: 1.0x)
Route 2: primary - major_road (187.6 units, terrain cost: 2.0x) 
...

Files created:
- maps/test_map.png (original map)
- optimized_maps/test_map_optimized.png (route visualization)
- optimization_results/test_results.json (detailed analysis)
```

## Output Files

The system generates organized outputs:

### Visual Files (`maps/` and `optimized_maps/`)
- **Original Maps**: Grayscale aerial maps with terrain barriers
- **Visualizations**: Color-coded route overlays with legends
- **Optimized Maps**: Final route networks with cost indicators

### Data Files (`generated_maps/` and `optimization_results/`)
- **Map Data**: Town locations, terrain barriers, cost parameters
- **Optimization Results**: Route details, efficiency metrics, AI analysis
- **Learning Data**: Training sessions, user feedback, performance insights

## Contributing

### Development Setup

1. **Install development dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```

2. **Run code formatting**:
   ```bash
   black src/ demos/ tests/ utils/
   ```

3. **Run linting**:
   ```bash
   flake8 src/ demos/ tests/ utils/
   ```

### Code Style

- Follow PEP 8 standards
- Use type hints where appropriate
- Include docstrings for all public methods
- Keep line length under 100 characters
- Use standard ASCII characters only (no unicode symbols)

### Adding New Features

1. Create feature in appropriate `src/` module
2. Add tests in `tests/` directory
3. Update documentation
4. Add demo if significant feature

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Acknowledgments

- Inspired by **Physarum polycephalum** research in network optimization
- Uses **Qwen AI** for advanced infrastructure analysis
- Implements **OpenCV** for computer vision processing
- Built with **Python 3.8+** for cross-platform compatibility