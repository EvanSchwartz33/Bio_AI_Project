#!/usr/bin/env python3
"""
Training Data Manager
Persistent storage and management of optimization training data for model improvement
"""

import json
import sqlite3
import numpy as np
import os
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
import hashlib

class TrainingDataManager:
    """
    Manages persistent storage of training data for continuous model improvement
    """
    
    def __init__(self, db_path: str = "training_data.db"):
        self.db_path = db_path
        self.data_folder = "training_data"
        
        os.makedirs(self.data_folder, exist_ok=True)
        self._init_database()
    
    def _init_database(self):
        """Initialize SQLite database for training data storage"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Training sessions table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS training_sessions (
            session_id TEXT PRIMARY KEY,
            map_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            num_towns INTEGER,
            optimization_method TEXT,
            total_routes INTEGER,
            total_road_length REAL,
            efficiency_score REAL,
            user_rating REAL DEFAULT NULL,
            feedback_text TEXT DEFAULT NULL,
            map_hash TEXT,
            success BOOLEAN DEFAULT TRUE
        )
        ''')
        
        # Optimization parameters table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS optimization_parameters (
            session_id TEXT,
            parameter_name TEXT,
            parameter_value TEXT,
            FOREIGN KEY (session_id) REFERENCES training_sessions (session_id)
        )
        ''')
        
        # Route performance table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS route_performance (
            session_id TEXT,
            route_id INTEGER,
            start_x INTEGER,
            start_y INTEGER,
            end_x INTEGER,
            end_y INTEGER,
            distance REAL,
            route_type TEXT,
            road_class TEXT,
            efficiency_rating REAL DEFAULT NULL,
            FOREIGN KEY (session_id) REFERENCES training_sessions (session_id)
        )
        ''')
        
        # Learned patterns table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS learned_patterns (
            pattern_id TEXT PRIMARY KEY,
            pattern_type TEXT,
            town_count_range TEXT,
            success_rate REAL,
            avg_efficiency REAL,
            pattern_data TEXT,
            usage_count INTEGER DEFAULT 0,
            last_used TEXT,
            created_date TEXT
        )
        ''')
        
        conn.commit()
        conn.close()
    
    def store_optimization_session(self, 
                                 map_data: Dict[str, Any],
                                 optimization_result: Dict[str, Any],
                                 performance_metrics: Dict[str, Any] = None) -> str:
        """Store a complete optimization session for training"""
        
        session_id = self._generate_session_id(map_data, optimization_result)
        timestamp = datetime.now().isoformat()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Extract basic metrics
            routes = optimization_result.get('optimized_routes', [])
            total_routes = len(routes)
            total_road_length = sum(route.get('distance', 0) for route in routes)
            
            # Calculate efficiency score
            efficiency_score = self._calculate_efficiency_score(map_data, optimization_result)
            
            # Generate map hash for similarity matching
            map_hash = self._generate_map_hash(map_data)
            
            # Store main session data
            cursor.execute('''
            INSERT OR REPLACE INTO training_sessions 
            (session_id, map_id, timestamp, num_towns, optimization_method, 
             total_routes, total_road_length, efficiency_score, map_hash, success)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                session_id,
                map_data.get('map_id', 'unknown'),
                timestamp,
                len(map_data.get('town_data', {}).get('towns', [])),
                optimization_result.get('optimization_method', 'unknown'),
                total_routes,
                total_road_length,
                efficiency_score,
                map_hash,
                True
            ))
            
            # Store optimization parameters
            params = self._extract_optimization_parameters(map_data, optimization_result)
            for param_name, param_value in params.items():
                cursor.execute('''
                INSERT INTO optimization_parameters (session_id, parameter_name, parameter_value)
                VALUES (?, ?, ?)
                ''', (session_id, param_name, str(param_value)))
            
            # Store individual route performance
            for i, route in enumerate(routes):
                cursor.execute('''
                INSERT INTO route_performance 
                (session_id, route_id, start_x, start_y, end_x, end_y, 
                 distance, route_type, road_class)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    session_id, i,
                    route['start']['x'], route['start']['y'],
                    route['end']['x'], route['end']['y'],
                    route.get('distance', 0),
                    route.get('type', 'unknown'),
                    route.get('road_class', 'unknown')
                ))
            
            conn.commit()
            print(f"Stored training session: {session_id}")
            
        except Exception as e:
            conn.rollback()
            print(f"Error storing training session: {e}")
            session_id = None
        
        finally:
            conn.close()
        
        return session_id
    
    def add_user_feedback(self, session_id: str, rating: float, feedback_text: str = None):
        """Add user feedback to a training session"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        UPDATE training_sessions 
        SET user_rating = ?, feedback_text = ?
        WHERE session_id = ?
        ''', (rating, feedback_text, session_id))
        
        conn.commit()
        conn.close()
        
        print(f"Added feedback to session {session_id}: rating={rating}")
    
    def get_similar_sessions(self, map_data: Dict[str, Any], limit: int = 5) -> List[Dict[str, Any]]:
        """Find similar optimization sessions for learning"""
        
        current_hash = self._generate_map_hash(map_data)
        num_towns = len(map_data.get('town_data', {}).get('towns', []))
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Find sessions with similar characteristics
        cursor.execute('''
        SELECT * FROM training_sessions 
        WHERE num_towns BETWEEN ? AND ? 
        AND success = TRUE
        AND user_rating IS NOT NULL
        ORDER BY user_rating DESC, efficiency_score DESC
        LIMIT ?
        ''', (max(1, num_towns - 2), num_towns + 2, limit))
        
        sessions = []
        columns = [desc[0] for desc in cursor.description]
        
        for row in cursor.fetchall():
            session = dict(zip(columns, row))
            sessions.append(session)
        
        conn.close()
        return sessions
    
    def extract_best_practices(self, min_rating: float = 7.0) -> Dict[str, Any]:
        """Extract best practices from highly rated sessions"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get high-performing sessions
        cursor.execute('''
        SELECT ts.*, GROUP_CONCAT(op.parameter_name || ':' || op.parameter_value) as parameters
        FROM training_sessions ts
        LEFT JOIN optimization_parameters op ON ts.session_id = op.session_id
        WHERE ts.user_rating >= ? AND ts.success = TRUE
        GROUP BY ts.session_id
        ORDER BY ts.user_rating DESC, ts.efficiency_score DESC
        ''', (min_rating,))
        
        best_sessions = cursor.fetchall()
        
        # Analyze patterns
        best_practices = {
            'high_performance_sessions': len(best_sessions),
            'average_rating': 0,
            'average_efficiency': 0,
            'common_parameters': {},
            'route_patterns': {},
            'town_count_recommendations': {}
        }
        
        if best_sessions:
            ratings = [session[7] for session in best_sessions if session[7]]  # user_rating column
            efficiencies = [session[6] for session in best_sessions]  # efficiency_score column
            
            best_practices['average_rating'] = np.mean(ratings) if ratings else 0
            best_practices['average_efficiency'] = np.mean(efficiencies)
            
            # Analyze town count patterns
            town_counts = {}
            for session in best_sessions:
                count = session[3]  # num_towns column
                if count not in town_counts:
                    town_counts[count] = {'sessions': 0, 'avg_rating': 0, 'ratings': []}
                town_counts[count]['sessions'] += 1
                if session[7]:  # user_rating
                    town_counts[count]['ratings'].append(session[7])
            
            for count, data in town_counts.items():
                if data['ratings']:
                    data['avg_rating'] = np.mean(data['ratings'])
                best_practices['town_count_recommendations'][count] = data
        
        conn.close()
        return best_practices
    
    def get_learning_insights(self) -> Dict[str, Any]:
        """Get insights from the training data for model improvement"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Basic statistics
        cursor.execute('SELECT COUNT(*) FROM training_sessions')
        total_sessions = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM training_sessions WHERE user_rating IS NOT NULL')
        rated_sessions = cursor.fetchone()[0]
        
        cursor.execute('SELECT AVG(user_rating) FROM training_sessions WHERE user_rating IS NOT NULL')
        avg_rating = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT AVG(efficiency_score) FROM training_sessions WHERE success = TRUE')
        avg_efficiency = cursor.fetchone()[0] or 0
        
        # Performance trends
        cursor.execute('''
        SELECT optimization_method, COUNT(*), AVG(user_rating), AVG(efficiency_score)
        FROM training_sessions 
        WHERE user_rating IS NOT NULL
        GROUP BY optimization_method
        ''')
        
        method_performance = {}
        for row in cursor.fetchall():
            method, count, rating, efficiency = row
            method_performance[method] = {
                'sessions': count,
                'avg_rating': rating or 0,
                'avg_efficiency': efficiency or 0
            }
        
        insights = {
            'total_sessions': total_sessions,
            'rated_sessions': rated_sessions,
            'average_rating': avg_rating,
            'average_efficiency': avg_efficiency,
            'method_performance': method_performance,
            'learning_coverage': rated_sessions / max(1, total_sessions),
            'data_quality_score': self._calculate_data_quality_score()
        }
        
        conn.close()
        return insights
    
    def generate_optimization_prompt_enhancement(self, map_data: Dict[str, Any]) -> str:
        """Generate prompt enhancement based on learned patterns"""
        
        similar_sessions = self.get_similar_sessions(map_data, limit=3)
        best_practices = self.extract_best_practices()
        
        enhancement = "\n\nLEARNED OPTIMIZATION INSIGHTS:\n"
        
        if similar_sessions:
            enhancement += f"Based on {len(similar_sessions)} similar cases:\n"
            for session in similar_sessions:
                if session['user_rating']:
                    enhancement += f"- High-rated solution (rating: {session['user_rating']:.1f}) used {session['total_routes']} routes\n"
        
        if best_practices['high_performance_sessions'] > 0:
            enhancement += f"\nBest practices from {best_practices['high_performance_sessions']} high-performing solutions:\n"
            enhancement += f"- Average efficiency target: {best_practices['average_efficiency']:.2f}\n"
            
            for town_count, data in best_practices['town_count_recommendations'].items():
                if data['avg_rating'] > 7.0:
                    enhancement += f"- For {town_count} towns: target ~{data['avg_rating']:.1f} rating\n"
        
        enhancement += "\nApply these insights to improve the current optimization.\n"
        
        return enhancement
    
    def _generate_session_id(self, map_data: Dict[str, Any], optimization_result: Dict[str, Any]) -> str:
        """Generate unique session ID"""
        
        content = f"{map_data.get('map_id', '')}{datetime.now().isoformat()}{len(optimization_result.get('optimized_routes', []))}"
        return hashlib.md5(content.encode()).hexdigest()[:16]
    
    def _generate_map_hash(self, map_data: Dict[str, Any]) -> str:
        """Generate hash for map similarity matching"""
        
        towns = map_data.get('town_data', {}).get('towns', [])
        
        # Create a normalized representation for hashing
        town_data = []
        for town in towns:
            town_data.append((town.get('size', 0), town.get('position', {}).get('x', 0), town.get('position', {}).get('y', 0)))
        
        # Sort by position for consistent hashing
        town_data.sort(key=lambda x: (x[1], x[2]))
        
        content = str(town_data)
        return hashlib.md5(content.encode()).hexdigest()[:12]
    
    def _calculate_efficiency_score(self, map_data: Dict[str, Any], optimization_result: Dict[str, Any]) -> float:
        """Calculate efficiency score for the optimization"""
        
        routes = optimization_result.get('optimized_routes', [])
        towns = map_data.get('town_data', {}).get('towns', [])
        
        if not routes or not towns:
            return 0.0
        
        total_length = sum(route.get('distance', 0) for route in routes)
        num_towns = len(towns)
        
        # Basic efficiency: connectivity per unit length
        connectivity_score = len(routes) / max(1, num_towns - 1)  # Normalized to minimum spanning tree
        length_efficiency = 1.0 / (1.0 + total_length / 1000)  # Normalized length penalty
        
        efficiency = (connectivity_score + length_efficiency) / 2.0
        return min(10.0, max(0.0, efficiency * 10))  # Scale to 0-10
    
    def _extract_optimization_parameters(self, map_data: Dict[str, Any], optimization_result: Dict[str, Any]) -> Dict[str, Any]:
        """Extract relevant parameters for learning"""
        
        towns = map_data.get('town_data', {}).get('towns', [])
        
        params = {
            'num_towns': len(towns),
            'optimization_method': optimization_result.get('optimization_method', 'unknown'),
            'total_routes': len(optimization_result.get('optimized_routes', [])),
            'map_dimensions': f"{map_data.get('image_dimensions', {}).get('width', 0)}x{map_data.get('image_dimensions', {}).get('height', 0)}"
        }
        
        # Add town size distribution
        if towns:
            sizes = [town.get('size', 0) for town in towns]
            params['avg_town_size'] = np.mean(sizes)
            params['town_size_variance'] = np.var(sizes)
        
        # Add clustering info
        clustering = map_data.get('spatial_relationships', {})
        if clustering:
            params['num_clusters'] = len(clustering.get('town_clusters', []))
        
        return params
    
    def _calculate_data_quality_score(self) -> float:
        """Calculate overall data quality score"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM training_sessions')
        total = cursor.fetchone()[0]
        
        if total == 0:
            return 0.0
        
        cursor.execute('SELECT COUNT(*) FROM training_sessions WHERE user_rating IS NOT NULL')
        with_feedback = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM training_sessions WHERE success = TRUE')
        successful = cursor.fetchone()[0]
        
        conn.close()
        
        feedback_coverage = with_feedback / total
        success_rate = successful / total
        
        return (feedback_coverage + success_rate) / 2.0
    
    def export_training_data(self, filename: str = None) -> str:
        """Export training data to JSON for backup/sharing"""
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.data_folder}/training_export_{timestamp}.json"
        
        conn = sqlite3.connect(self.db_path)
        
        # Export all tables
        export_data = {}
        
        tables = ['training_sessions', 'optimization_parameters', 'route_performance', 'learned_patterns']
        
        for table in tables:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {table}")
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            
            export_data[table] = {
                'columns': columns,
                'data': [dict(zip(columns, row)) for row in rows]
            }
        
        conn.close()
        
        with open(filename, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        print(f"Training data exported to: {filename}")
        return filename
    
    def import_training_data(self, filename: str):
        """Import training data from JSON file"""
        
        with open(filename, 'r') as f:
            import_data = json.load(f)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            for table_name, table_data in import_data.items():
                if table_name in ['training_sessions', 'optimization_parameters', 'route_performance', 'learned_patterns']:
                    for row_data in table_data['data']:
                        columns = ', '.join(row_data.keys())
                        placeholders = ', '.join(['?' for _ in row_data.keys()])
                        values = list(row_data.values())
                        
                        cursor.execute(f'''
                        INSERT OR REPLACE INTO {table_name} ({columns})
                        VALUES ({placeholders})
                        ''', values)
            
            conn.commit()
            print(f"Training data imported from: {filename}")
            
        except Exception as e:
            conn.rollback()
            print(f"Error importing training data: {e}")
        
        finally:
            conn.close()

def main():
    """Demo of the training data manager"""
    
    print("Training Data Manager Demo")
    print("=" * 40)
    
    manager = TrainingDataManager()
    
    # Demo data storage
    sample_map_data = {
        'map_id': 'demo_training',
        'town_data': {
            'towns': [
                {'position': {'x': 100, 'y': 100}, 'size': 20},
                {'position': {'x': 200, 'y': 150}, 'size': 25},
                {'position': {'x': 150, 'y': 250}, 'size': 15}
            ]
        },
        'image_dimensions': {'width': 400, 'height': 300}
    }
    
    sample_optimization = {
        'optimization_method': 'demo_method',
        'optimized_routes': [
            {'start': {'x': 100, 'y': 100}, 'end': {'x': 200, 'y': 150}, 'distance': 111.8, 'type': 'primary'},
            {'start': {'x': 200, 'y': 150}, 'end': {'x': 150, 'y': 250}, 'distance': 111.8, 'type': 'primary'}
        ]
    }
    
    # Store training session
    session_id = manager.store_optimization_session(sample_map_data, sample_optimization)
    
    # Add feedback
    manager.add_user_feedback(session_id, 8.5, "Good connectivity, efficient routes")
    
    # Get insights
    insights = manager.get_learning_insights()
    print(f"Learning insights: {insights}")
    
    # Export data
    export_file = manager.export_training_data()
    print(f"Data exported to: {export_file}")

if __name__ == "__main__":
    main()