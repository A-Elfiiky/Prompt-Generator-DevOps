import json
import os
from datetime import datetime, timedelta
from typing import Dict, List
from collections import defaultdict, Counter
import statistics

class DashboardAnalytics:
    """Enhanced dashboard with analytics and management features"""
    
    def __init__(self):
        self.data_dir = 'data'
        self.prompts_file = os.path.join(self.data_dir, 'prompts.json')
        self.feedback_file = os.path.join(self.data_dir, 'feedback.json')
        self.analytics_file = os.path.join(self.data_dir, 'analytics.json')
        self.usage_file = os.path.join(self.data_dir, 'usage_tracking.json')
        
    def get_comprehensive_analytics(self) -> Dict:
        """Get comprehensive analytics for the dashboard"""
        prompts = self._load_prompts()
        feedback = self._load_feedback()
        usage_data = self._load_usage_data()
        
        return {
            'overview': self._get_overview_stats(prompts, feedback),
            'tool_analytics': self._get_tool_analytics(prompts, feedback),
            'category_analytics': self._get_category_analytics(prompts),
            'complexity_analytics': self._get_complexity_analytics(prompts),
            'usage_trends': self._get_usage_trends(usage_data),
            'quality_metrics': self._get_quality_metrics(prompts, feedback),
            'recent_activity': self._get_recent_activity(prompts, feedback),
            'top_performing': self._get_top_performing_prompts(prompts, feedback)
        }
    
    def _load_prompts(self) -> List[Dict]:
        """Load prompts from JSON file"""
        if os.path.exists(self.prompts_file):
            with open(self.prompts_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _load_feedback(self) -> List[Dict]:
        """Load feedback from JSON file"""
        if os.path.exists(self.feedback_file):
            with open(self.feedback_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _load_usage_data(self) -> List[Dict]:
        """Load usage tracking data"""
        if os.path.exists(self.usage_file):
            with open(self.usage_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def track_usage(self, action: str, tool: str = None, prompt_id: str = None, user_agent: str = None, user_id: str = None, metadata: Dict = None):
        """Track user actions for analytics"""
        usage_data = self._load_usage_data()
        
        usage_entry = {
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'tool': tool,
            'prompt_id': prompt_id,
            'user_id': user_id,
            'user_agent': user_agent,
            'metadata': metadata or {}
        }
        
        usage_data.append(usage_entry)
        
        # Keep only last 10000 entries to prevent file from growing too large
        if len(usage_data) > 10000:
            usage_data = usage_data[-10000:]
        
        os.makedirs(self.data_dir, exist_ok=True)
        with open(self.usage_file, 'w', encoding='utf-8') as f:
            json.dump(usage_data, f, indent=2)
    
    def _get_overview_stats(self, prompts: List[Dict], feedback: List[Dict]) -> Dict:
        """Get overview statistics"""
        total_prompts = len(prompts)
        total_feedback = len(feedback)
        
        # Calculate average rating
        ratings = [f['rating'] for f in feedback if f.get('rating')]
        avg_rating = statistics.mean(ratings) if ratings else 0
        
        # Get unique tools and categories
        tools = set(p['tool'] for p in prompts)
        categories = set(p['category'] for p in prompts)
        
        # Calculate usage stats
        total_usage = sum(p.get('usage_count', 0) for p in prompts)
        
        return {
            'total_prompts': total_prompts,
            'total_tools': len(tools),
            'total_categories': len(categories),
            'total_feedback': total_feedback,
            'average_rating': round(avg_rating, 2),
            'total_usage': total_usage,
            'prompts_this_week': self._count_prompts_in_period(prompts, days=7),
            'prompts_this_month': self._count_prompts_in_period(prompts, days=30)
        }
    
    def _get_tool_analytics(self, prompts: List[Dict], feedback: List[Dict]) -> Dict:
        """Get analytics by tool"""
        tool_stats = defaultdict(lambda: {
            'count': 0,
            'usage': 0,
            'ratings': [],
            'categories': set()
        })
        
        for prompt in prompts:
            tool = prompt['tool']
            tool_stats[tool]['count'] += 1
            tool_stats[tool]['usage'] += prompt.get('usage_count', 0)
            tool_stats[tool]['categories'].add(prompt['category'])
        
        # Add feedback data
        for fb in feedback:
            prompt = next((p for p in prompts if p['id'] == fb['prompt_id']), None)
            if prompt:
                tool_stats[prompt['tool']]['ratings'].append(fb['rating'])
        
        # Process results
        result = {}
        for tool, stats in tool_stats.items():
            avg_rating = statistics.mean(stats['ratings']) if stats['ratings'] else 0
            result[tool] = {
                'prompt_count': stats['count'],
                'total_usage': stats['usage'],
                'average_rating': round(avg_rating, 2),
                'category_count': len(stats['categories']),
                'categories': list(stats['categories'])
            }
        
        return result
    
    def _get_category_analytics(self, prompts: List[Dict]) -> Dict:
        """Get analytics by category"""
        category_stats = defaultdict(lambda: {
            'count': 0,
            'tools': set(),
            'complexity_levels': []
        })
        
        for prompt in prompts:
            category = prompt['category']
            category_stats[category]['count'] += 1
            category_stats[category]['tools'].add(prompt['tool'])
            
            # Try to get complexity from prompt data
            complexity = prompt.get('complexity', 'Unknown')
            category_stats[category]['complexity_levels'].append(complexity)
        
        # Process results
        result = {}
        for category, stats in category_stats.items():
            complexity_counter = Counter(stats['complexity_levels'])
            most_common_complexity = complexity_counter.most_common(1)[0][0] if complexity_counter else 'Unknown'
            
            result[category] = {
                'prompt_count': stats['count'],
                'tool_count': len(stats['tools']),
                'tools': list(stats['tools']),
                'most_common_complexity': most_common_complexity,
                'complexity_distribution': dict(complexity_counter)
            }
        
        return result
    
    def _get_complexity_analytics(self, prompts: List[Dict]) -> Dict:
        """Get analytics by complexity level"""
        complexity_stats = defaultdict(int)
        
        for prompt in prompts:
            complexity = prompt.get('complexity', 'Unknown')
            complexity_stats[complexity] += 1
        
        total = sum(complexity_stats.values())
        
        result = {}
        for complexity, count in complexity_stats.items():
            percentage = (count / total * 100) if total > 0 else 0
            result[complexity] = {
                'count': count,
                'percentage': round(percentage, 1)
            }
        
        return result
    
    def _get_usage_trends(self, usage_data: List[Dict]) -> Dict:
        """Get usage trends over time"""
        if not usage_data:
            return {'daily': {}, 'weekly': {}, 'actions': {}}
        
        # Group by date
        daily_usage = defaultdict(int)
        action_counts = defaultdict(int)
        
        for entry in usage_data:
            date = entry['timestamp'][:10]  # YYYY-MM-DD
            daily_usage[date] += 1
            action_counts[entry['action']] += 1
        
        # Get last 30 days
        today = datetime.now()
        last_30_days = {}
        for i in range(30):
            date = (today - timedelta(days=i)).strftime('%Y-%m-%d')
            last_30_days[date] = daily_usage.get(date, 0)
        
        return {
            'daily': dict(sorted(last_30_days.items())),
            'actions': dict(action_counts),
            'total_actions': len(usage_data)
        }
    
    def _get_quality_metrics(self, prompts: List[Dict], feedback: List[Dict]) -> Dict:
        """Get quality metrics"""
        if not feedback:
            return {
                'average_rating': 0,
                'rating_distribution': {},
                'high_quality_prompts': 0,
                'needs_improvement': 0
            }
        
        ratings = [f['rating'] for f in feedback]
        rating_distribution = Counter(ratings)
        
        # Calculate quality categories
        prompt_ratings = {}
        for fb in feedback:
            if fb['prompt_id'] not in prompt_ratings:
                prompt_ratings[fb['prompt_id']] = []
            prompt_ratings[fb['prompt_id']].append(fb['rating'])
        
        high_quality = 0  # Average rating >= 4
        needs_improvement = 0  # Average rating < 3
        
        for prompt_id, rating_list in prompt_ratings.items():
            avg_rating = statistics.mean(rating_list)
            if avg_rating >= 4:
                high_quality += 1
            elif avg_rating < 3:
                needs_improvement += 1
        
        return {
            'average_rating': round(statistics.mean(ratings), 2),
            'rating_distribution': dict(rating_distribution),
            'high_quality_prompts': high_quality,
            'needs_improvement': needs_improvement,
            'total_rated_prompts': len(prompt_ratings)
        }
    
    def _get_recent_activity(self, prompts: List[Dict], feedback: List[Dict]) -> Dict:
        """Get recent activity"""
        # Recent prompts (last 7 days)
        recent_prompts = []
        cutoff_date = (datetime.now() - timedelta(days=7)).isoformat()
        
        for prompt in prompts:
            if prompt.get('created_date', '') >= cutoff_date:
                recent_prompts.append({
                    'id': prompt['id'],
                    'use_case': prompt['use_case'],
                    'tool': prompt['tool'],
                    'created_date': prompt['created_date']
                })
        
        # Recent feedback (last 7 days)
        recent_feedback = []
        for fb in feedback:
            if fb.get('timestamp', '') >= cutoff_date:
                recent_feedback.append({
                    'prompt_id': fb['prompt_id'],
                    'rating': fb['rating'],
                    'timestamp': fb['timestamp']
                })
        
        return {
            'recent_prompts': sorted(recent_prompts, key=lambda x: x['created_date'], reverse=True)[:10],
            'recent_feedback': sorted(recent_feedback, key=lambda x: x['timestamp'], reverse=True)[:10]
        }
    
    def _get_top_performing_prompts(self, prompts: List[Dict], feedback: List[Dict]) -> Dict:
        """Get top performing prompts"""
        # Calculate performance scores
        prompt_scores = {}
        
        for prompt in prompts:
            score = 0
            prompt_id = prompt['id']
            
            # Usage score (30% weight)
            usage_score = min(prompt.get('usage_count', 0) / 10, 1) * 30
            
            # Rating score (70% weight)
            prompt_feedback = [f for f in feedback if f['prompt_id'] == prompt_id]
            if prompt_feedback:
                avg_rating = statistics.mean([f['rating'] for f in prompt_feedback])
                rating_score = (avg_rating / 5) * 70
            else:
                rating_score = 0
            
            total_score = usage_score + rating_score
            
            prompt_scores[prompt_id] = {
                'prompt': prompt,
                'score': total_score,
                'usage_count': prompt.get('usage_count', 0),
                'rating': avg_rating if prompt_feedback else 0,
                'feedback_count': len(prompt_feedback)
            }
        
        # Sort by score
        top_prompts = sorted(prompt_scores.values(), key=lambda x: x['score'], reverse=True)[:10]
        
        return {
            'top_by_score': top_prompts,
            'most_used': sorted(prompts, key=lambda x: x.get('usage_count', 0), reverse=True)[:5],
            'highest_rated': self._get_highest_rated_prompts(prompts, feedback)
        }
    
    def _get_highest_rated_prompts(self, prompts: List[Dict], feedback: List[Dict]) -> List[Dict]:
        """Get highest rated prompts"""
        prompt_ratings = {}
        
        for fb in feedback:
            if fb['prompt_id'] not in prompt_ratings:
                prompt_ratings[fb['prompt_id']] = []
            prompt_ratings[fb['prompt_id']].append(fb['rating'])
        
        # Calculate average ratings (minimum 2 ratings required)
        rated_prompts = []
        for prompt in prompts:
            if prompt['id'] in prompt_ratings and len(prompt_ratings[prompt['id']]) >= 2:
                avg_rating = statistics.mean(prompt_ratings[prompt['id']])
                rated_prompts.append({
                    'prompt': prompt,
                    'average_rating': avg_rating,
                    'rating_count': len(prompt_ratings[prompt['id']])
                })
        
        return sorted(rated_prompts, key=lambda x: x['average_rating'], reverse=True)[:5]
    
    def _count_prompts_in_period(self, prompts: List[Dict], days: int) -> int:
        """Count prompts created in the last N days"""
        cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
        return len([p for p in prompts if p.get('created_date', '') >= cutoff_date])
    
    def generate_report(self, report_type: str = 'comprehensive') -> Dict:
        """Generate various types of reports"""
        analytics = self.get_comprehensive_analytics()
        
        if report_type == 'summary':
            return {
                'type': 'summary',
                'generated_at': datetime.now().isoformat(),
                'overview': analytics['overview'],
                'top_tools': dict(sorted(
                    analytics['tool_analytics'].items(),
                    key=lambda x: x[1]['prompt_count'],
                    reverse=True
                )[:3])
            }
        
        elif report_type == 'quality':
            return {
                'type': 'quality',
                'generated_at': datetime.now().isoformat(),
                'quality_metrics': analytics['quality_metrics'],
                'top_performing': analytics['top_performing'],
                'recommendations': self._generate_quality_recommendations(analytics)
            }
        
        else:  # comprehensive
            return {
                'type': 'comprehensive',
                'generated_at': datetime.now().isoformat(),
                **analytics
            }
    
    def _generate_quality_recommendations(self, analytics: Dict) -> List[str]:
        """Generate recommendations based on analytics"""
        recommendations = []
        
        quality_metrics = analytics['quality_metrics']
        tool_analytics = analytics['tool_analytics']
        
        # Rating-based recommendations
        if quality_metrics['average_rating'] < 3.5:
            recommendations.append("Consider reviewing and improving prompt quality - average rating is below 3.5")
        
        if quality_metrics['needs_improvement'] > 0:
            recommendations.append(f"{quality_metrics['needs_improvement']} prompts need improvement (rating < 3)")
        
        # Tool coverage recommendations
        tool_counts = {tool: stats['prompt_count'] for tool, stats in tool_analytics.items()}
        min_tool_count = min(tool_counts.values()) if tool_counts else 0
        max_tool_count = max(tool_counts.values()) if tool_counts else 0
        
        if max_tool_count > min_tool_count * 2:
            recommendations.append("Consider balancing prompt distribution across tools")
        
        # Usage-based recommendations
        low_usage_tools = [tool for tool, stats in tool_analytics.items() if stats['total_usage'] < 5]
        if low_usage_tools:
            recommendations.append(f"Low usage detected for: {', '.join(low_usage_tools)}")
        
        return recommendations
