# 📊 Call Analytics - Reporting & CRM Integration
# app/call_analytics.py

import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

class CallAnalytics:
    """
    📊 Comprehensive call analytics and reporting system
    
    Features:
    - Performance metrics calculation
    - Lead scoring and categorization
    - Conversion tracking
    - CRM integration data
    - Business intelligence insights
    """
    
    def __init__(self):
        """Initialize analytics system"""
        
        self.analytics_data = {}
        self.performance_cache = {}
        
        print("📊 CallAnalytics initialized")
    
    def analyze_call(self, call_handler) -> Dict[str, Any]:
        """🔍 Comprehensive call analysis"""
        
        call_summary = call_handler.get_call_summary()
        
        analysis = {
            'basic_metrics': self._calculate_basic_metrics(call_summary),
            'conversation_analysis': self._analyze_conversation_flow(call_summary),
            'education_insights': self._analyze_education_data(call_summary),
            'lead_assessment': self._assess_lead_quality(call_summary),
            'performance_metrics': self._calculate_performance_metrics(call_summary),
            'business_insights': self._generate_business_insights(call_summary),
            'next_actions': self._recommend_next_actions(call_summary),
            'crm_data': self._prepare_crm_data(call_summary)
        }
        
        # Cache analysis
        self.analytics_data[call_summary['call_sid']] = analysis
        
        return analysis
    
    def _calculate_basic_metrics(self, call_summary: Dict) -> Dict[str, Any]:
        """📈 Calculate basic call metrics"""
        
        return {
            'call_duration_estimate': call_summary['total_attempts'] * 30,  # seconds
            'total_interactions': call_summary['total_attempts'],
            'conversation_steps': len(set(call_summary.get('intent_history', []))),
            'final_step_reached': call_summary['final_step'],
            'escalation_occurred': call_summary['escalation_triggered'],
            'cost_efficiency': call_summary['total_cost'] / max(call_summary['total_attempts'], 1),
            'completion_rate': self._calculate_step_completion_rate(call_summary['final_step'])
        }
    
    def _analyze_conversation_flow(self, call_summary: Dict) -> Dict[str, Any]:
        """🔄 Analyze conversation flow patterns"""
        
        intent_history = call_summary.get('intent_history', [])
        repeat_counts = call_summary.get('repeat_counts', {})
        
        return {
            'flow_efficiency': self._calculate_flow_efficiency(intent_history),
            'intent_distribution': self._analyze_intent_distribution(repeat_counts),
            'conversation_path': ' → '.join(intent_history[-10:]),  # Last 10 intents
            'repetition_patterns': self._identify_repetition_patterns(repeat_counts),
            'conversation_quality_score': self._calculate_conversation_quality(call_summary),
            'engagement_indicators': self._identify_engagement_indicators(intent_history),
            'friction_points': self._identify_friction_points(call_summary)
        }
    
    def _analyze_education_data(self, call_summary: Dict) -> Dict[str, Any]:
        """🎓 Analyze education-specific data"""
        
        education_state = call_summary.get('education_state', {})
        
        return {
            'parent_verification_success': education_state.get('parent_verified', False),
            'student_profile': {
                'class': education_state.get('student_class'),
                'exam_interest': education_state.get('exam_interest'),
                'preparation_status': education_state.get('preparation_status'),
                'coaching_status': education_state.get('coaching_status')
            },
            'engagement_level': self._assess_engagement_level(education_state),
            'objections_raised': education_state.get('objections_raised', []),
            'positive_indicators': self._identify_positive_indicators(education_state),
            'qualification_completeness': self._calculate_qualification_completeness(education_state),
            'decision_maker_profile': education_state.get('decision_maker', 'unknown')
        }
    
    def _assess_lead_quality(self, call_summary: Dict) -> Dict[str, Any]:
        """🏆 Comprehensive lead quality assessment"""
        
        education_state = call_summary.get('education_state', {})
        lead_score = education_state.get('lead_score', 0)
        
        return {
            'lead_score': lead_score,
            'lead_category': self._categorize_lead(lead_score),
            'conversion_probability': call_summary.get('conversion_probability', 0.0),
            'lead_temperature': self._assess_lead_temperature(education_state),
            'priority_level': self._determine_priority_level(education_state),
            'follow_up_urgency': self._assess_follow_up_urgency(education_state),
            'deal_potential': self._estimate_deal_potential(education_state),
            'competitive_risk': self._assess_competitive_risk(education_state)
        }
    
    def _calculate_performance_metrics(self, call_summary: Dict) -> Dict[str, Any]:
        """⚡ Calculate system performance metrics"""
        
        return {
            'intent_accuracy': self._calculate_intent_accuracy(call_summary),
            'response_efficiency': self._calculate_response_efficiency(call_summary),
            'cost_per_lead': self._calculate_cost_per_lead(call_summary),
            'automation_rate': self._calculate_automation_rate(call_summary),
            'error_rate': self._calculate_error_rate(call_summary),
            'customer_satisfaction_estimate': self._estimate_satisfaction(call_summary),
            'platform_performance': {
                'call_mode': call_summary.get('call_mode', 'unknown'),
                'audio_quality_score': self._estimate_audio_quality(call_summary),
                'stt_performance_score': self._estimate_stt_performance(call_summary)
            }
        }
    
    def _generate_business_insights(self, call_summary: Dict) -> Dict[str, Any]:
        """💡 Generate actionable business insights"""
        
        education_state = call_summary.get('education_state', {})
        
        insights = {
            'market_segment': self._identify_market_segment(education_state),
            'customer_journey_stage': self._identify_journey_stage(education_state),
            'value_proposition_fit': self._assess_value_prop_fit(education_state),
            'competitive_positioning': self._analyze_competitive_position(education_state),
            'upsell_opportunities': self._identify_upsell_opportunities(education_state),
            'retention_risk_factors': self._identify_retention_risks(education_state),
            'product_fit_score': self._calculate_product_fit(education_state)
        }
        
        return insights
    
    def _recommend_next_actions(self, call_summary: Dict) -> List[Dict[str, Any]]:
        """🎯 Recommend specific next actions"""
        
        education_state = call_summary.get('education_state', {})
        lead_score = education_state.get('lead_score', 0)
        
        recommendations = []
        
        # High-priority actions
        if education_state.get('guidance_requested'):
            recommendations.append({
                'action': 'schedule_guidance_call',
                'priority': 'urgent',
                'timeline': 'within_24_hours',
                'owner': 'academic_counselor',
                'expected_outcome': 'conversion',
                'success_probability': 0.6
            })
        
        if education_state.get('demo_class_interest'):
            recommendations.append({
                'action': 'send_demo_class_invitation',
                'priority': 'high',
                'timeline': 'within_2_hours',
                'owner': 'product_team',
                'expected_outcome': 'engagement',
                'success_probability': 0.7
            })
        
        if education_state.get('whatsapp_consent'):
            recommendations.append({
                'action': 'send_whatsapp_study_materials',
                'priority': 'medium',
                'timeline': 'within_4_hours',
                'owner': 'content_team',
                'expected_outcome': 'engagement',
                'success_probability': 0.5
            })
        
        # Medium-priority actions
        if lead_score >= 60:
            recommendations.append({
                'action': 'assign_dedicated_counselor',
                'priority': 'medium',
                'timeline': 'within_48_hours',
                'owner': 'sales_team',
                'expected_outcome': 'nurturing',
                'success_probability': 0.8
            })
        
        # Objection handling
        for objection in education_state.get('objections_raised', []):
            recommendations.append({
                'action': f'address_{objection}_objection',
                'priority': 'medium',
                'timeline': 'within_1_week',
                'owner': 'retention_specialist',
                'expected_outcome': 'objection_resolution',
                'success_probability': 0.4
            })
        
        # Follow-up actions
        if lead_score >= 40:
            recommendations.append({
                'action': 'schedule_follow_up_call',
                'priority': 'low',
                'timeline': 'within_1_week',
                'owner': 'telecalling_team',
                'expected_outcome': 're_engagement',
                'success_probability': 0.3
            })
        
        return sorted(recommendations, key=lambda x: {'urgent': 4, 'high': 3, 'medium': 2, 'low': 1}[x['priority']], reverse=True)
    
    def _prepare_crm_data(self, call_summary: Dict) -> Dict[str, Any]:
        """🔗 Prepare data for CRM integration"""
        
        education_state = call_summary.get('education_state', {})
        
        return {
            'contact_info': {
                'phone_number': call_summary['from_number'],
                'call_sid': call_summary['call_sid'],
                'preferred_language': 'hindi',
                'communication_preference': self._determine_comm_preference(education_state)
            },
            'lead_data': {
                'source': 'unacademy_retention_call',
                'lead_score': education_state.get('lead_score', 0),
                'lead_status': self._determine_lead_status(education_state),
                'qualification_level': self._calculate_qualification_level(education_state),
                'interest_level': education_state.get('interest_level', 'unknown'),
                'budget_indication': self._assess_budget_indication(education_state),
                'timeline_indication': self._assess_timeline_indication(education_state)
            },
            'student_profile': {
                'current_class': education_state.get('student_class'),
                'target_exams': education_state.get('exam_interest'),
                'preparation_stage': education_state.get('preparation_status'),
                'current_coaching': education_state.get('coaching_status'),
                'decision_maker': education_state.get('decision_maker')
            },
            'interaction_summary': {
                'call_outcome': self._determine_call_outcome(call_summary),
                'objections_raised': education_state.get('objections_raised', []),
                'interests_expressed': self._extract_interests(education_state),
                'next_steps_agreed': self._extract_next_steps(education_state),
                'follow_up_required': education_state.get('follow_up_needed', False)
            },
            'tags': self._generate_crm_tags(call_summary),
            'custom_fields': {
                'call_duration_estimate': call_summary['total_attempts'] * 30,
                'conversation_quality_score': self._calculate_conversation_quality(call_summary),
                'engagement_score': self._calculate_engagement_score(call_summary),
                'conversion_probability': call_summary.get('conversion_probability', 0.0)
            }
        }
    
    # ================= HELPER METHODS =================
    
    def _calculate_step_completion_rate(self, final_step: str) -> float:
        """Calculate how far the conversation progressed"""
        step_scores = {
            'opening': 0.2,
            'introduction': 0.4,
            'qualification': 0.6,
            'interested_response': 0.8,
            'objection_handling': 0.7,
            'closing': 1.0
        }
        return step_scores.get(final_step, 0.0)
    
    def _calculate_flow_efficiency(self, intent_history: List[str]) -> float:
        """Calculate conversation flow efficiency"""
        if not intent_history:
            return 0.0
        
        # Ideal flow should have minimal repetition
        unique_intents = len(set(intent_history))
        total_intents = len(intent_history)
        
        efficiency = unique_intents / total_intents if total_intents > 0 else 0.0
        return min(efficiency * 1.2, 1.0)  # Boost efficiency score slightly
    
    def _analyze_intent_distribution(self, repeat_counts: Dict[str, int]) -> Dict[str, Any]:
        """Analyze distribution of intents"""
        if not repeat_counts:
            return {'total_intents': 0, 'most_common': None, 'distribution': {}}
        
        total = sum(repeat_counts.values())
        most_common = max(repeat_counts.items(), key=lambda x: x[1])
        
        distribution = {intent: count/total for intent, count in repeat_counts.items()}
        
        return {
            'total_intents': total,
            'unique_intents': len(repeat_counts),
            'most_common_intent': most_common[0],
            'most_common_count': most_common[1],
            'distribution_percentages': distribution,
            'diversity_score': len(repeat_counts) / total if total > 0 else 0.0
        }
    
    def _identify_repetition_patterns(self, repeat_counts: Dict[str, int]) -> List[str]:
        """Identify concerning repetition patterns"""
        patterns = []
        
        for intent, count in repeat_counts.items():
            if count >= 3:
                patterns.append(f"High repetition of '{intent}' ({count} times)")
        
        return patterns
    
    def _calculate_conversation_quality(self, call_summary: Dict) -> float:
        """Calculate overall conversation quality score"""
        quality_score = 100.0
        
        # Reduce for excessive attempts
        attempts = call_summary['total_attempts']
        if attempts > 6:
            quality_score -= (attempts - 6) * 5
        
        # Reduce for escalation
        if call_summary['escalation_triggered']:
            quality_score -= 20
        
        # Reduce for excessive repetition
        consecutive_same = call_summary.get('consecutive_same_intent', 0)
        if consecutive_same >= 3:
            quality_score -= 15
        
        # Bonus for completion
        completion_rate = self._calculate_step_completion_rate(call_summary['final_step'])
        quality_score += completion_rate * 20
        
        return max(0, min(100, quality_score))
    
    def _identify_engagement_indicators(self, intent_history: List[str]) -> List[str]:
        """Identify positive engagement indicators"""
        indicators = []
        
        high_engagement_intents = [
            'highly_interested', 'need_information', 'positive', 
            'jee_interested', 'neet_interested', 'guidance_requested'
        ]
        
        for intent in high_engagement_intents:
            if intent in intent_history:
                indicators.append(f"Expressed {intent.replace('_', ' ')}")
        
        return indicators
    
    def _identify_friction_points(self, call_summary: Dict) -> List[str]:
        """Identify points of friction in conversation"""
        friction_points = []
        
        repeat_counts = call_summary.get('repeat_counts', {})
        
        # High clarification requests
        if repeat_counts.get('clarification_needed', 0) >= 2:
            friction_points.append("Communication difficulties")
        
        # Objections
        objections = call_summary.get('education_state', {}).get('objections_raised', [])
        if objections:
            friction_points.append(f"Objections raised: {', '.join(objections)}")
        
        # Escalation
        if call_summary['escalation_triggered']:
            friction_points.append("Conversation escalated")
        
        return friction_points
    
    def _assess_engagement_level(self, education_state: Dict) -> str:
        """Assess customer engagement level"""
        engagement_score = 0
        
        if education_state.get('parent_verified'):
            engagement_score += 1
        if education_state.get('guidance_requested'):
            engagement_score += 2
        if education_state.get('demo_class_interest'):
            engagement_score += 2
        if education_state.get('whatsapp_consent'):
            engagement_score += 1
        if education_state.get('exam_interest') in ['jee', 'neet']:
            engagement_score += 1
        
        if engagement_score >= 5:
            return 'high'
        elif engagement_score >= 3:
            return 'medium'
        else:
            return 'low'
    
    def _identify_positive_indicators(self, education_state: Dict) -> List[str]:
        """Identify positive indicators for conversion"""
        indicators = []
        
        if education_state.get('parent_verified'):
            indicators.append("Parent verified")
        if education_state.get('guidance_requested'):
            indicators.append("Guidance call requested")
        if education_state.get('demo_class_interest'):
            indicators.append("Demo class interest")
        if education_state.get('exam_interest') in ['jee', 'neet']:
            indicators.append("Clear exam focus")
        if education_state.get('student_class') in ['11th', '12th']:
            indicators.append("Target demographic")
        if not education_state.get('objections_raised'):
            indicators.append("No major objections")
        
        return indicators
    
    def _calculate_qualification_completeness(self, education_state: Dict) -> float:
        """Calculate how complete the qualification process is"""
        required_fields = ['student_class', 'exam_interest', 'preparation_status']
        completed_fields = sum(1 for field in required_fields if education_state.get(field))
        
        return completed_fields / len(required_fields)
    
    def _categorize_lead(self, lead_score: int) -> str:
        """Categorize lead based on score"""
        if lead_score >= 80:
            return 'hot'
        elif lead_score >= 60:
            return 'warm'
        elif lead_score >= 40:
            return 'cold'
        else:
            return 'unqualified'
    
    def _assess_lead_temperature(self, education_state: Dict) -> str:
        """Assess lead temperature based on engagement"""
        if education_state.get('guidance_requested') or education_state.get('demo_class_interest'):
            return 'hot'
        elif education_state.get('whatsapp_consent') or education_state.get('exam_interest') in ['jee', 'neet']:
            return 'warm'
        elif education_state.get('parent_verified'):
            return 'lukewarm'
        else:
            return 'cold'
    
    def _determine_priority_level(self, education_state: Dict) -> str:
        """Determine follow-up priority level"""
        lead_score = education_state.get('lead_score', 0)
        
        if lead_score >= 70 and education_state.get('guidance_requested'):
            return 'urgent'
        elif lead_score >= 60:
            return 'high'
        elif lead_score >= 40:
            return 'medium'
        else:
            return 'low'
    
    def _assess_follow_up_urgency(self, education_state: Dict) -> str:
        """Assess urgency of follow-up"""
        if education_state.get('guidance_requested'):
            return 'within_24_hours'
        elif education_state.get('demo_class_interest'):
            return 'within_48_hours'
        elif education_state.get('whatsapp_consent'):
            return 'within_1_week'
        else:
            return 'within_2_weeks'
    
    def _estimate_deal_potential(self, education_state: Dict) -> str:
        """Estimate potential deal value"""
        if education_state.get('student_class') in ['11th', '12th'] and education_state.get('exam_interest') in ['jee', 'neet']:
            return 'high_value'
        elif education_state.get('exam_interest') in ['jee', 'neet']:
            return 'medium_value'
        else:
            return 'low_value'
    
    def _assess_competitive_risk(self, education_state: Dict) -> str:
        """Assess risk of losing to competitors"""
        if 'already_coaching' in education_state.get('objections_raised', []):
            return 'high_risk'
        elif education_state.get('preparation_status') == 'started':
            return 'medium_risk'
        else:
            return 'low_risk'
    
    # ================= CRM HELPER METHODS =================
    
    def _determine_comm_preference(self, education_state: Dict) -> str:
        """Determine communication preference"""
        if education_state.get('whatsapp_consent'):
            return 'whatsapp'
        elif education_state.get('guidance_requested'):
            return 'phone_call'
        else:
            return 'phone'
    
    def _determine_lead_status(self, education_state: Dict) -> str:
        """Determine lead status for CRM"""
        if education_state.get('guidance_requested'):
            return 'hot_lead'
        elif education_state.get('demo_class_interest'):
            return 'warm_lead'
        elif education_state.get('lead_score', 0) >= 40:
            return 'qualified_lead'
        else:
            return 'prospect'
    
    def _calculate_qualification_level(self, education_state: Dict) -> str:
        """Calculate qualification level"""
        completeness = self._calculate_qualification_completeness(education_state)
        
        if completeness >= 0.8:
            return 'fully_qualified'
        elif completeness >= 0.6:
            return 'partially_qualified'
        else:
            return 'unqualified'
    
    def _assess_budget_indication(self, education_state: Dict) -> str:
        """Assess budget indication"""
        if 'fee_concern' in education_state.get('objections_raised', []):
            return 'budget_sensitive'
        elif education_state.get('student_class') in ['11th', '12th']:
            return 'likely_budget_available'
        else:
            return 'unknown'
    
    def _assess_timeline_indication(self, education_state: Dict) -> str:
        """Assess timeline indication"""
        if education_state.get('preparation_status') == 'started':
            return 'immediate'
        elif education_state.get('student_class') in ['10th', '11th']:
            return 'planning_ahead'
        elif 'too_early' in education_state.get('objections_raised', []):
            return 'future_consideration'
        else:
            return 'unknown'
    
    def _determine_call_outcome(self, call_summary: Dict) -> str:
        """Determine overall call outcome"""
        education_state = call_summary.get('education_state', {})
        
        if education_state.get('guidance_requested'):
            return 'guidance_scheduled'
        elif education_state.get('demo_class_interest'):
            return 'demo_interested'
        elif education_state.get('whatsapp_consent'):
            return 'materials_requested'
        elif call_summary.get('escalation_triggered'):
            return 'call_escalated'
        elif education_state.get('lead_score', 0) >= 40:
            return 'follow_up_required'
        else:
            return 'not_interested'
    
    def _extract_interests(self, education_state: Dict) -> List[str]:
        """Extract expressed interests"""
        interests = []
        
        if education_state.get('exam_interest'):
            interests.append(f"{education_state['exam_interest']}_exam")
        
        if education_state.get('guidance_requested'):
            interests.append('career_guidance')
        
        if education_state.get('demo_class_interest'):
            interests.append('demo_class')
        
        return interests
    
    def _extract_next_steps(self, education_state: Dict) -> List[str]:
        """Extract agreed next steps"""
        next_steps = []
        
        if education_state.get('guidance_requested'):
            next_steps.append('schedule_guidance_call')
        
        if education_state.get('whatsapp_consent'):
            next_steps.append('send_whatsapp_materials')
        
        if education_state.get('demo_class_interest'):
            next_steps.append('arrange_demo_class')
        
        return next_steps
    
    def _generate_crm_tags(self, call_summary: Dict) -> List[str]:
        """Generate CRM tags for the lead"""
        tags = []
        
        education_state = call_summary.get('education_state', {})
        
        # Class tags
        if education_state.get('student_class'):
            tags.append(f"class_{education_state['student_class']}")
        
        # Exam tags
        if education_state.get('exam_interest'):
            tags.append(f"exam_{education_state['exam_interest']}")
        
        # Interest tags
        if education_state.get('guidance_requested'):
            tags.append("guidance_requested")
        if education_state.get('demo_class_interest'):
            tags.append("demo_interested")
        
        # Lead quality tags
        lead_score = education_state.get('lead_score', 0)
        if lead_score >= 60:
            tags.append("high_quality_lead")
        
        # Platform tags
        call_mode = call_summary.get('call_mode', 'unknown')
        tags.append(f"platform_{call_mode}")
        
        return tags
    
    def _calculate_engagement_score(self, call_summary: Dict) -> float:
        """Calculate engagement score"""
        education_state = call_summary.get('education_state', {})
        
        score = 0.0
        
        # Positive engagement indicators
        if education_state.get('parent_verified'):
            score += 0.2
        if education_state.get('guidance_requested'):
            score += 0.3
        if education_state.get('demo_class_interest'):
            score += 0.2
        if education_state.get('whatsapp_consent'):
            score += 0.1
        
        # Reduce for objections
        objections_count = len(education_state.get('objections_raised', []))
        score -= objections_count * 0.1
        
        # Reduce for escalation
        if call_summary.get('escalation_triggered'):
            score -= 0.2
        
        return max(0.0, min(1.0, score))
    
    # ================= PERFORMANCE CALCULATION METHODS =================
    
    def _calculate_intent_accuracy(self, call_summary: Dict) -> float:
        """Calculate intent detection accuracy estimate"""
        # This is an estimate based on conversation flow
        intent_history = call_summary.get('intent_history', [])
        
        if not intent_history:
            return 0.0
        
        # Smooth conversation flow indicates good accuracy
        flow_efficiency = self._calculate_flow_efficiency(intent_history)
        
        # Low clarification requests indicate good accuracy
        clarification_rate = call_summary.get('repeat_counts', {}).get('clarification_needed', 0) / len(intent_history)
        
        accuracy_estimate = flow_efficiency * (1 - clarification_rate)
        return min(1.0, accuracy_estimate)
    
    def _calculate_response_efficiency(self, call_summary: Dict) -> float:
        """Calculate response efficiency"""
        total_attempts = call_summary.get('total_attempts', 1)
        
        # Efficient calls should complete in fewer attempts
        if total_attempts <= 4:
            return 1.0
        elif total_attempts <= 6:
            return 0.8
        elif total_attempts <= 8:
            return 0.6
        else:
            return 0.4
    
    def _calculate_cost_per_lead(self, call_summary: Dict) -> float:
        """Calculate cost per qualified lead"""
        total_cost = call_summary.get('total_cost', 0)
        lead_score = call_summary.get('education_state', {}).get('lead_score', 0)
        
        if lead_score >= 40:  # Qualified lead
            return total_cost
        else:
            return 0  # No qualified lead generated
    
    def _calculate_automation_rate(self, call_summary: Dict) -> float:
        """Calculate automation rate (non-escalated responses)"""
        total_attempts = call_summary.get('total_attempts', 1)
        
        if call_summary.get('escalation_triggered'):
            # Some responses were automated
            escalation_point = total_attempts * 0.8  # Estimate when escalation happened
            return escalation_point / total_attempts
        else:
            return 1.0  # Fully automated
    
    def _calculate_error_rate(self, call_summary: Dict) -> float:
        """Calculate estimated error rate"""
        repeat_counts = call_summary.get('repeat_counts', {})
        
        # Errors indicated by clarification requests
        clarification_count = repeat_counts.get('clarification_needed', 0)
        total_attempts = call_summary.get('total_attempts', 1)
        
        return clarification_count / total_attempts
    
    def _estimate_satisfaction(self, call_summary: Dict) -> float:
        """Estimate customer satisfaction"""
        satisfaction_score = 0.5  # Neutral starting point
        
        education_state = call_summary.get('education_state', {})
        
        # Positive indicators
        if education_state.get('guidance_requested'):
            satisfaction_score += 0.3
        if education_state.get('whatsapp_consent'):
            satisfaction_score += 0.1
        if not education_state.get('objections_raised'):
            satisfaction_score += 0.1
        
        # Negative indicators
        if call_summary.get('escalation_triggered'):
            satisfaction_score -= 0.2
        if len(education_state.get('objections_raised', [])) >= 2:
            satisfaction_score -= 0.1
        
        return max(0.0, min(1.0, satisfaction_score))
    
    def _estimate_audio_quality(self, call_summary: Dict) -> float:
        """Estimate audio quality based on conversation flow"""
        # Good audio quality = fewer clarification requests
        repeat_counts = call_summary.get('repeat_counts', {})
        clarification_rate = repeat_counts.get('clarification_needed', 0) / max(call_summary.get('total_attempts', 1), 1)
        
        # Invert clarification rate to get quality score
        quality_score = 1.0 - (clarification_rate * 2)  # Amplify impact
        return max(0.0, min(1.0, quality_score))
    
    def _estimate_stt_performance(self, call_summary: Dict) -> float:
        """Estimate STT performance based on intent accuracy"""
        intent_accuracy = self._calculate_intent_accuracy(call_summary)
        
        # STT performance correlates with intent accuracy
        return intent_accuracy
    
    # ================= BUSINESS INSIGHT METHODS =================
    
    def _identify_market_segment(self, education_state: Dict) -> str:
        """Identify market segment"""
        student_class = education_state.get('student_class')
        exam_interest = education_state.get('exam_interest')
        
        if student_class in ['11th', '12th'] and exam_interest in ['jee', 'neet']:
            return 'premium_competitive_exam'
        elif student_class in ['10th', '11th']:
            return 'early_preparation'
        elif exam_interest in ['jee', 'neet']:
            return 'competitive_exam_focused'
        else:
            return 'general_education'
    
    def _identify_journey_stage(self, education_state: Dict) -> str:
        """Identify customer journey stage"""
        if education_state.get('guidance_requested'):
            return 'decision_stage'
        elif education_state.get('demo_class_interest'):
            return 'evaluation_stage'
        elif education_state.get('exam_interest'):
            return 'consideration_stage'
        elif education_state.get('parent_verified'):
            return 'awareness_stage'
        else:
            return 'unknown_stage'
    
    def _assess_value_prop_fit(self, education_state: Dict) -> str:
        """Assess value proposition fit"""
        fit_score = 0
        
        if education_state.get('exam_interest') in ['jee', 'neet']:
            fit_score += 2
        if education_state.get('student_class') in ['11th', '12th']:
            fit_score += 2
        if education_state.get('preparation_status') in ['started', 'planning']:
            fit_score += 1
        if not education_state.get('objections_raised'):
            fit_score += 1
        
        if fit_score >= 5:
            return 'excellent_fit'
        elif fit_score >= 3:
            return 'good_fit'
        elif fit_score >= 2:
            return 'moderate_fit'
        else:
            return 'poor_fit'
    
    def _analyze_competitive_position(self, education_state: Dict) -> str:
        """Analyze competitive positioning"""
        if 'already_coaching' in education_state.get('objections_raised', []):
            return 'competitive_threat'
        elif education_state.get('preparation_status') == 'not_started':
            return 'first_mover_advantage'
        else:
            return 'neutral_position'
    
    def _identify_upsell_opportunities(self, education_state: Dict) -> List[str]:
        """Identify upsell opportunities"""
        opportunities = []
        
        if education_state.get('exam_interest') in ['jee', 'neet']:
            opportunities.append('premium_coaching_package')
        
        if education_state.get('student_class') in ['11th', '12th']:
            opportunities.append('crash_course_program')
        
        if education_state.get('guidance_requested'):
            opportunities.append('personalized_mentoring')
        
        return opportunities
    
    def _identify_retention_risks(self, education_state: Dict) -> List[str]:
        """Identify retention risk factors"""
        risks = []
        
        if 'already_coaching' in education_state.get('objections_raised', []):
            risks.append('existing_competitor')
        
        if 'fee_concern' in education_state.get('objections_raised', []):
            risks.append('price_sensitivity')
        
        if education_state.get('decision_maker') != 'parent':
            risks.append('decision_authority_unclear')
        
        return risks
    
    def _calculate_product_fit(self, education_state: Dict) -> float:
        """Calculate product-market fit score"""
        fit_score = 0.0
        
        # Target demographic alignment
        if education_state.get('student_class') in ['11th', '12th']:
            fit_score += 0.3
        
        # Exam alignment
        if education_state.get('exam_interest') in ['jee', 'neet']:
            fit_score += 0.3
        
        # Preparation timing
        if education_state.get('preparation_status') in ['started', 'planning']:
            fit_score += 0.2
        
        # Engagement level
        if education_state.get('guidance_requested') or education_state.get('demo_class_interest'):
            fit_score += 0.2
        
        return min(1.0, fit_score)
    
    # ================= AGGREGATE ANALYTICS =================
    
    def get_aggregate_metrics(self, call_summaries: List[Dict]) -> Dict[str, Any]:
        """📈 Calculate aggregate metrics across multiple calls"""
        
        if not call_summaries:
            return {}
        
        total_calls = len(call_summaries)
        
        # Cost metrics
        total_cost = sum(call.get('total_cost', 0) for call in call_summaries)
        avg_cost_per_call = total_cost / total_calls
        
        # Conversion metrics
        conversions = sum(1 for call in call_summaries 
                         if call.get('education_state', {}).get('guidance_requested', False))
        conversion_rate = conversions / total_calls
        
        # Quality metrics
        escalations = sum(1 for call in call_summaries if call.get('escalation_triggered', False))
        escalation_rate = escalations / total_calls
        
        # Lead distribution
        lead_scores = [call.get('education_state', {}).get('lead_score', 0) 
                      for call in call_summaries]
        avg_lead_score = sum(lead_scores) / len(lead_scores) if lead_scores else 0
        
        return {
            'total_calls': total_calls,
            'cost_metrics': {
                'total_cost': total_cost,
                'average_cost_per_call': avg_cost_per_call,
                'cost_per_conversion': total_cost / conversions if conversions > 0 else 0
            },
            'conversion_metrics': {
                'total_conversions': conversions,
                'conversion_rate': conversion_rate,
                'average_lead_score': avg_lead_score
            },
            'quality_metrics': {
                'escalation_rate': escalation_rate,
                'average_attempts': sum(call.get('total_attempts', 0) for call in call_summaries) / total_calls
            },
            'recommendations': self._generate_aggregate_recommendations(call_summaries)
        }
    
    def _generate_aggregate_recommendations(self, call_summaries: List[Dict]) -> List[str]:
        """Generate system-wide recommendations"""
        recommendations = []
        
        # Analyze common patterns
        escalation_rate = sum(1 for call in call_summaries if call.get('escalation_triggered', False)) / len(call_summaries)
        
        if escalation_rate > 0.2:
            recommendations.append("High escalation rate detected - review conversation flow")
        
        # Analyze intent patterns
        all_intents = []
        for call in call_summaries:
            all_intents.extend(call.get('intent_history', []))
        
        if all_intents and (all_intents.count('clarification_needed') / len(all_intents) > 0.1):
            recommendations.append("High clarification requests - improve STT quality")
        
        # Analyze conversion patterns
        conversion_rate = sum(1 for call in call_summaries 
                            if call.get('education_state', {}).get('guidance_requested', False)) / len(call_summaries)
        
        if conversion_rate < 0.1:
            recommendations.append("Low conversion rate - review value proposition")
        
        return recommendations
    
    def export_for_bi_tools(self, call_summaries: List[Dict]) -> Dict[str, Any]:
        """📊 Export data in format suitable for BI tools"""
        
        export_data = {
            'summary_metrics': self.get_aggregate_metrics(call_summaries),
            'individual_calls': [],
            'export_metadata': {
                'generated_at': datetime.now().isoformat(),
                'total_calls': len(call_summaries),
                'export_version': '1.0'
            }
        }
        
        for call in call_summaries:
            export_data['individual_calls'].append({
                'call_id': call.get('call_sid'),
                'phone_number': call.get('from_number'),
                'lead_score': call.get('education_state', {}).get('lead_score', 0),
                'conversion_probability': call.get('conversion_probability', 0.0),
                'call_outcome': self._determine_call_outcome(call),
                'cost': call.get('total_cost', 0),
                'duration_estimate': call.get('total_attempts', 0) * 30
            })
        
        return export_data

# ======================== UTILITY FUNCTIONS ========================

def analyze_single_call(call_handler) -> Dict[str, Any]:
    """🔍 Analyze a single call"""
    analytics = CallAnalytics()
    return analytics.analyze_call(call_handler)

def generate_daily_report(call_summaries: List[Dict]) -> Dict[str, Any]:
    """📊 Generate daily performance report"""
    analytics = CallAnalytics()
    return analytics.get_aggregate_metrics(call_summaries)

def export_for_crm(call_summaries: List[Dict]) -> List[Dict[str, Any]]:
    """🔗 Export call data for CRM integration"""
    analytics = CallAnalytics()
    return [analytics._prepare_crm_data(call) for call in call_summaries]

# ======================== TESTING ========================

def test_call_analytics():
    """🧪 Test call analytics functionality"""
    
    print("🧪 Testing Call Analytics")
    print("="*40)
    
    # Create mock call summary
    mock_call_summary = {
        'call_sid': 'test_call_123',
        'from_number': '+919876543210',
        'total_attempts': 5,
        'total_cost': 0.025,
        'final_step': 'interested_response',
        'escalation_triggered': False,
        'intent_history': ['parent_confirmed', 'jee_interested', 'class_11th', 'highly_interested'],
        'repeat_counts': {'parent_confirmed': 1, 'jee_interested': 1, 'class_11th': 1, 'highly_interested': 1},
        'consecutive_same_intent': 1,
        'education_state': {
            'parent_verified': True,
            'student_class': '11th',
            'exam_interest': 'jee',
            'interest_level': 'high',
            'guidance_requested': True,
            'lead_score': 75,
            'objections_raised': []
        },
        'conversion_probability': 0.8,
        'call_mode': 'twilio'
    }
    
    # Test analytics
    analytics = CallAnalytics()
    
    # Create mock handler with get_call_summary method
    class MockHandler:
        def get_call_summary(self):
            return mock_call_summary
    
    analysis = analytics.analyze_call(MockHandler())
    
    print(f"✅ Basic metrics calculated: {analysis['basic_metrics']['completion_rate']}")
    print(f"✅ Lead assessment: {analysis['lead_assessment']['lead_category']}")
    print(f"✅ Next actions: {len(analysis['next_actions'])} recommendations")
    print(f"✅ CRM data prepared: {len(analysis['crm_data']['tags'])} tags")
    print(f"✅ Business insights: {analysis['business_insights']['market_segment']}")
    
    # Test aggregate metrics
    aggregate = analytics.get_aggregate_metrics([mock_call_summary])
    print(f"✅ Aggregate metrics: {aggregate['conversion_metrics']['conversion_rate']}")
    
    print("🎉 Call analytics test completed successfully!")
    return True

if __name__ == "__main__":
    # Run tests when script is executed directly
    test_call_analytics()