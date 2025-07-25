#!/usr/bin/env python3
"""
Training Analysis Tools
Advanced analytics and visualization for training data insights
"""

import sqlite3
import json
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import os
from training_data_manager import TrainingDataManager

class TrainingAnalyzer:
    """
    Advanced analytics for training data analysis and visualization
    """
    
    def __init__(self, db_path: str = "training_data.db"):
        self.training_manager = TrainingDataManager(db_path)
        self.db_path = db_path
        self.output_folder = "training_analysis"
        
        os.makedirs(self.output_folder, exist_ok=True)
    
    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate comprehensive performance analysis report"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        report = {
            'summary': {},
            'performance_trends': {},
            'method_comparison': {},
            'efficiency_analysis': {},
            'user_satisfaction': {},
            'recommendations': []
        }
        
        # Summary statistics
        cursor.execute('SELECT COUNT(*) FROM training_sessions')
        total_sessions = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM training_sessions WHERE user_rating IS NOT NULL')
        rated_sessions = cursor.fetchone()[0]
        
        cursor.execute('SELECT AVG(user_rating), MIN(user_rating), MAX(user_rating) FROM training_sessions WHERE user_rating IS NOT NULL')
        rating_stats = cursor.fetchone()
        
        cursor.execute('SELECT AVG(efficiency_score), MIN(efficiency_score), MAX(efficiency_score) FROM training_sessions')
        efficiency_stats = cursor.fetchone()
        
        report['summary'] = {
            'total_sessions': total_sessions,
            'rated_sessions': rated_sessions,
            'rating_coverage': rated_sessions / max(1, total_sessions),
            'avg_rating': rating_stats[0] or 0,
            'min_rating': rating_stats[1] or 0,
            'max_rating': rating_stats[2] or 0,
            'avg_efficiency': efficiency_stats[0] or 0,
            'min_efficiency': efficiency_stats[1] or 0,
            'max_efficiency': efficiency_stats[2] or 0
        }
        
        # Performance trends over time
        cursor.execute('''
        SELECT DATE(timestamp) as date, COUNT(*), AVG(user_rating), AVG(efficiency_score)
        FROM training_sessions 
        WHERE timestamp >= datetime('now', '-30 days')
        GROUP BY DATE(timestamp)
        ORDER BY date
        ''')
        
        trends = cursor.fetchall()
        report['performance_trends'] = {
            'daily_data': [
                {
                    'date': row[0],
                    'sessions': row[1],
                    'avg_rating': row[2] or 0,
                    'avg_efficiency': row[3] or 0
                }
                for row in trends
            ]
        }
        
        # Method comparison
        cursor.execute('''
        SELECT optimization_method, 
               COUNT(*) as sessions,
               AVG(user_rating) as avg_rating,
               AVG(efficiency_score) as avg_efficiency,
               AVG(total_routes) as avg_routes,
               AVG(total_road_length) as avg_length
        FROM training_sessions 
        GROUP BY optimization_method
        ''')
        
        methods = cursor.fetchall()
        report['method_comparison'] = {
            row[0]: {
                'sessions': row[1],
                'avg_rating': row[2] or 0,
                'avg_efficiency': row[3] or 0,
                'avg_routes': row[4] or 0,
                'avg_length': row[5] or 0
            }
            for row in methods
        }
        
        # Efficiency vs Rating correlation
        cursor.execute('''
        SELECT efficiency_score, user_rating 
        FROM training_sessions 
        WHERE user_rating IS NOT NULL AND efficiency_score IS NOT NULL
        ''')
        
        correlations = cursor.fetchall()
        if correlations:
            efficiencies = [row[0] for row in correlations]
            ratings = [row[1] for row in correlations]
            correlation = np.corrcoef(efficiencies, ratings)[0, 1] if len(correlations) > 1 else 0
            
            report['efficiency_analysis'] = {
                'efficiency_rating_correlation': correlation,
                'sample_size': len(correlations),
                'high_efficiency_high_rating': len([r for e, r in correlations if e > 5 and r > 7]),
                'efficiency_threshold_analysis': self._analyze_efficiency_thresholds(correlations)
            }
        
        # User satisfaction analysis
        cursor.execute('''
        SELECT num_towns, AVG(user_rating), COUNT(*)
        FROM training_sessions 
        WHERE user_rating IS NOT NULL
        GROUP BY num_towns
        ORDER BY num_towns
        ''')
        
        satisfaction_by_towns = cursor.fetchall()
        report['user_satisfaction'] = {
            'by_town_count': {
                row[0]: {'avg_rating': row[1], 'sessions': row[2]}
                for row in satisfaction_by_towns
            },
            'satisfaction_trends': self._analyze_satisfaction_trends()
        }
        
        # Generate recommendations
        report['recommendations'] = self._generate_recommendations(report)
        
        conn.close()
        
        # Save report
        report_path = f"{self.output_folder}/performance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"Performance report saved: {report_path}")
        return report
    
    def _analyze_efficiency_thresholds(self, correlations: List[Tuple[float, float]]) -> Dict[str, Any]:
        """Analyze efficiency thresholds for different rating levels"""
        
        if not correlations:
            return {}
        
        rating_ranges = [
            (8.0, 10.0, 'excellent'),
            (6.0, 8.0, 'good'),
            (4.0, 6.0, 'fair'),
            (0.0, 4.0, 'poor')
        ]
        
        analysis = {}
        
        for min_rating, max_rating, label in rating_ranges:
            matching = [(e, r) for e, r in correlations if min_rating <= r < max_rating]
            
            if matching:
                efficiencies = [e for e, r in matching]
                analysis[label] = {
                    'count': len(matching),
                    'avg_efficiency': np.mean(efficiencies),
                    'min_efficiency': np.min(efficiencies),
                    'max_efficiency': np.max(efficiencies),
                    'efficiency_std': np.std(efficiencies)
                }
        
        return analysis
    
    def _analyze_satisfaction_trends(self) -> Dict[str, Any]:
        """Analyze user satisfaction trends"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Satisfaction by time periods
        cursor.execute('''
        SELECT 
            CASE 
                WHEN timestamp >= datetime('now', '-7 days') THEN 'last_week'
                WHEN timestamp >= datetime('now', '-30 days') THEN 'last_month'
                ELSE 'older'
            END as period,
            AVG(user_rating), COUNT(*)
        FROM training_sessions 
        WHERE user_rating IS NOT NULL
        GROUP BY period
        ''')
        
        time_trends = {row[0]: {'avg_rating': row[1], 'sessions': row[2]} for row in cursor.fetchall()}
        
        # Satisfaction by optimization complexity
        cursor.execute('''
        SELECT 
            CASE 
                WHEN total_routes <= 5 THEN 'simple'
                WHEN total_routes <= 10 THEN 'moderate'
                ELSE 'complex'
            END as complexity,
            AVG(user_rating), COUNT(*)
        FROM training_sessions 
        WHERE user_rating IS NOT NULL
        GROUP BY complexity
        ''')
        
        complexity_trends = {row[0]: {'avg_rating': row[1], 'sessions': row[2]} for row in cursor.fetchall()}
        
        conn.close()
        
        return {
            'time_periods': time_trends,
            'complexity_levels': complexity_trends
        }
    
    def _generate_recommendations(self, report: Dict[str, Any]) -> List[str]:
        """Generate actionable recommendations based on analysis"""
        
        recommendations = []
        summary = report['summary']
        
        # Rating coverage recommendations
        if summary['rating_coverage'] < 0.5:
            recommendations.append("Increase user feedback collection - only {:.1%} of sessions have ratings".format(summary['rating_coverage']))
        
        # Performance recommendations
        if summary['avg_rating'] < 7.0:
            recommendations.append("Focus on improving optimization quality - average rating is {:.1f}/10".format(summary['avg_rating']))
        
        # Method recommendations
        methods = report['method_comparison']
        if methods:
            best_method = max(methods.items(), key=lambda x: x[1]['avg_rating'])
            if best_method[1]['sessions'] > 1:
                recommendations.append(f"Consider using '{best_method[0]}' method more often - highest avg rating: {best_method[1]['avg_rating']:.1f}")
        
        # Efficiency recommendations
        efficiency_analysis = report.get('efficiency_analysis', {})
        correlation = efficiency_analysis.get('efficiency_rating_correlation', 0)
        
        if correlation < 0.5:
            recommendations.append("Low correlation between efficiency score and user ratings - review efficiency calculation")
        
        # Town count recommendations
        satisfaction = report['user_satisfaction']['by_town_count']
        if satisfaction:
            best_town_count = max(satisfaction.items(), key=lambda x: x[1]['avg_rating'])
            recommendations.append(f"Optimize for {best_town_count[0]} towns performs best (rating: {best_town_count[1]['avg_rating']:.1f})")
        
        return recommendations
    
    def create_visualizations(self, report: Dict[str, Any] = None):
        """Create visualization charts for training data analysis"""
        
        if report is None:
            report = self.generate_performance_report()
        
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            
            # Set style
            plt.style.use('seaborn-v0_8' if 'seaborn-v0_8' in plt.style.available else 'default')
            
            # 1. Rating distribution
            self._plot_rating_distribution()
            
            # 2. Performance trends over time
            self._plot_performance_trends(report['performance_trends'])
            
            # 3. Method comparison
            self._plot_method_comparison(report['method_comparison'])
            
            # 4. Efficiency vs Rating scatter
            self._plot_efficiency_rating_correlation()
            
            print(f"Visualizations saved to {self.output_folder}/")
            
        except ImportError:
            print("Matplotlib not available - skipping visualizations")
    
    def _plot_rating_distribution(self):
        """Plot distribution of user ratings"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT user_rating FROM training_sessions WHERE user_rating IS NOT NULL')
        ratings = [row[0] for row in cursor.fetchall()]
        
        if ratings:
            plt.figure(figsize=(10, 6))
            plt.hist(ratings, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
            plt.xlabel('User Rating (0-10)')
            plt.ylabel('Frequency')
            plt.title('Distribution of User Ratings')
            plt.grid(True, alpha=0.3)
            
            # Add statistics
            mean_rating = np.mean(ratings)
            plt.axvline(mean_rating, color='red', linestyle='--', label=f'Mean: {mean_rating:.1f}')
            plt.legend()
            
            plt.tight_layout()
            plt.savefig(f'{self.output_folder}/rating_distribution.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        conn.close()
    
    def _plot_performance_trends(self, trends: Dict[str, Any]):
        """Plot performance trends over time"""
        
        daily_data = trends['daily_data']
        
        if daily_data:
            dates = [data['date'] for data in daily_data]
            ratings = [data['avg_rating'] for data in daily_data]
            efficiencies = [data['avg_efficiency'] for data in daily_data]
            
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
            
            # Ratings trend
            ax1.plot(dates, ratings, marker='o', color='blue', label='Average Rating')
            ax1.set_ylabel('Average Rating')
            ax1.set_title('Performance Trends Over Time')
            ax1.grid(True, alpha=0.3)
            ax1.legend()
            
            # Efficiency trend
            ax2.plot(dates, efficiencies, marker='s', color='green', label='Average Efficiency')
            ax2.set_xlabel('Date')
            ax2.set_ylabel('Average Efficiency')
            ax2.grid(True, alpha=0.3)
            ax2.legend()
            
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig(f'{self.output_folder}/performance_trends.png', dpi=300, bbox_inches='tight')
            plt.close()
    
    def _plot_method_comparison(self, methods: Dict[str, Dict[str, Any]]):
        """Plot comparison of optimization methods"""
        
        if not methods:
            return
        
        method_names = list(methods.keys())
        ratings = [methods[name]['avg_rating'] for name in method_names]
        efficiencies = [methods[name]['avg_efficiency'] for name in method_names]
        sessions = [methods[name]['sessions'] for name in method_names]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Rating comparison
        bars1 = ax1.bar(method_names, ratings, alpha=0.7, color='coral')
        ax1.set_ylabel('Average Rating')
        ax1.set_title('Average Rating by Optimization Method')
        ax1.tick_params(axis='x', rotation=45)
        
        # Add session count labels
        for bar, session_count in zip(bars1, sessions):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'n={session_count}', ha='center', va='bottom')
        
        # Efficiency comparison
        bars2 = ax2.bar(method_names, efficiencies, alpha=0.7, color='lightgreen')
        ax2.set_ylabel('Average Efficiency')
        ax2.set_title('Average Efficiency by Optimization Method')
        ax2.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_folder}/method_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_efficiency_rating_correlation(self):
        """Plot efficiency vs rating correlation"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT efficiency_score, user_rating 
        FROM training_sessions 
        WHERE user_rating IS NOT NULL AND efficiency_score IS NOT NULL
        ''')
        
        data = cursor.fetchall()
        
        if data:
            efficiencies = [row[0] for row in data]
            ratings = [row[1] for row in data]
            
            plt.figure(figsize=(10, 8))
            plt.scatter(efficiencies, ratings, alpha=0.6, color='purple')
            
            # Add trend line
            if len(data) > 1:
                z = np.polyfit(efficiencies, ratings, 1)
                p = np.poly1d(z)
                plt.plot(sorted(efficiencies), p(sorted(efficiencies)), "r--", alpha=0.8)
                
                # Calculate correlation
                correlation = np.corrcoef(efficiencies, ratings)[0, 1]
                plt.text(0.05, 0.95, f'Correlation: {correlation:.3f}', 
                        transform=plt.gca().transAxes, bbox=dict(boxstyle="round", facecolor='wheat'))
            
            plt.xlabel('Efficiency Score')
            plt.ylabel('User Rating')
            plt.title('Efficiency Score vs User Rating Correlation')
            plt.grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(f'{self.output_folder}/efficiency_rating_correlation.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        conn.close()
    
    def export_analysis_summary(self) -> str:
        """Export a comprehensive analysis summary"""
        
        report = self.generate_performance_report()
        
        # Create text summary
        summary_text = f"""
TRAINING DATA ANALYSIS SUMMARY
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*60}

OVERVIEW
--------
Total Sessions: {report['summary']['total_sessions']}
Rated Sessions: {report['summary']['rated_sessions']} ({report['summary']['rating_coverage']:.1%})
Average Rating: {report['summary']['avg_rating']:.2f}/10
Average Efficiency: {report['summary']['avg_efficiency']:.2f}

PERFORMANCE METRICS
------------------
Rating Range: {report['summary']['min_rating']:.1f} - {report['summary']['max_rating']:.1f}
Efficiency Range: {report['summary']['min_efficiency']:.2f} - {report['summary']['max_efficiency']:.2f}

METHOD COMPARISON
----------------
"""
        
        for method, stats in report['method_comparison'].items():
            summary_text += f"{method}: {stats['sessions']} sessions, {stats['avg_rating']:.1f} avg rating\n"
        
        summary_text += f"\nRECOMMENDATIONS\n{'-'*14}\n"
        for i, rec in enumerate(report['recommendations'], 1):
            summary_text += f"{i}. {rec}\n"
        
        # Save summary
        summary_path = f"{self.output_folder}/analysis_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(summary_path, 'w') as f:
            f.write(summary_text)
        
        print(f"Analysis summary saved: {summary_path}")
        return summary_path

def main():
    """Demo of training analysis tools"""
    
    print("Training Analysis Tools Demo")
    print("=" * 40)
    
    analyzer = TrainingAnalyzer()
    
    # Generate performance report
    print("Generating performance report...")
    report = analyzer.generate_performance_report()
    
    # Create visualizations
    print("Creating visualizations...")
    analyzer.create_visualizations(report)
    
    # Export summary
    print("Exporting analysis summary...")
    summary_path = analyzer.export_analysis_summary()
    
    print(f"\nAnalysis complete!")
    print(f"Reports saved in: {analyzer.output_folder}/")

if __name__ == "__main__":
    main()