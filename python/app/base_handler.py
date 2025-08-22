# 🔧 Base Handler - Common Functionality Foundation
# app/base_handler.py

import os
import time
from datetime import datetime
from typing import Dict, List, Optional, Any
from difflib import SequenceMatcher

class BaseHandler:
    """
    🔧 Base handler providing common functionality for all call handlers
    
    Features:
    - Session management
    - Cost tracking
    - Intent history management
    - Education state initialization
    - Escalation logic
    - Common utilities
    """
    
    # Class-level session storage
    _sessions = {}
    
    def __init__(self, call_id: str, from_number: str):
        """Initialize base handler with common functionality"""
        
        # Call identification
        self.call_sid = call_id
        self.from_number = from_number
        self.call_mode = 'unknown'  # Will be set by specific handlers
        
        # Conversation state
        self.step = "opening"
        self.attempts = 0
        self.total_cost = 0.0
        self.start_time = time.time()
        
        # Intent tracking
        self.intent_history = []
        self.repeat_counts = {}
        self.consecutive_same_intent = 0
        self.last_intent = None
        
        # Escalation management
        self.escalation_triggered = False
        self.escalation_count = 0
        
        # Responses storage
        self.responses = []
        
        # Education state initialization
        self.education_state = {
            'parent_verified': False,
            'student_class': '',
            'exam_interest': '',
            'preparation_status': '',
            'coaching_status': '',
            'interest_level': '',
            'decision_maker': '',
            'guidance_requested': False,
            'demo_class_interest': False,
            'whatsapp_consent': False,
            'objections_raised': [],
            'follow_up_needed': False,
            'lead_score': 0
        }
        
        # Audio state management
        self.audio_state = {
            'playing': False,
            'current_file': None,
            'can_interrupt': True,
            'pause_timestamp': None,
            'interrupted': False,
            'customer_speaking': False,
            'interruption_count': 0
        }
        
        # Store session
        BaseHandler._sessions[call_id] = self
        
        print(f"🔧 BaseHandler initialized for call {call_id} from {from_number}")
    
    # ================= SESSION MANAGEMENT =================
    
    @classmethod
    def get_session(cls, call_sid):
        """Get existing session by call SID"""
        return cls._sessions.get(call_sid)
    
    @classmethod
    def remove_session(cls, call_sid):
        """Remove session from memory"""
        if call_sid in cls._sessions:
            del cls._sessions[call_sid]
            print(f"🗑️ Session removed: {call_sid}")
    
    @classmethod
    def get_active_sessions_count(cls):
        """Get count of active sessions"""
        return len(cls._sessions)
    
    @classmethod
    def get_active_sessions(cls):
        """Get all active sessions"""
        return cls._sessions
    
    @classmethod
    def get_session_stats(cls):
        """Get detailed session statistics for dashboard"""
        if not cls._sessions:
            return {
                'total_active_calls': 0,
                'average_call_duration': 0,
                'total_system_cost': 0,
                'average_lead_score': 0,
                'sessions_by_step': {},
                'sessions': []
            }
        
        sessions = list(cls._sessions.values())
        
        total_duration = sum(session.get_call_duration() for session in sessions)
        total_cost = sum(session.total_cost for session in sessions)
        total_lead_score = sum(session.education_state['lead_score'] for session in sessions)
        
        # Count sessions by step
        sessions_by_step = {}
        for session in sessions:
            step = session.step
            sessions_by_step[step] = sessions_by_step.get(step, 0) + 1
        
        return {
            'total_active_calls': len(sessions),
            'average_call_duration': total_duration / len(sessions) if sessions else 0,
            'total_system_cost': total_cost,
            'average_lead_score': total_lead_score / len(sessions) if sessions else 0,
            'sessions_by_step': sessions_by_step,
            'sessions': [
                {
                    'call_sid': session.call_sid,
                    'from_number': session.from_number,
                    'step': session.step,
                    'duration': session.get_call_duration(),
                    'lead_score': session.education_state['lead_score'],
                    'attempts': session.attempts,
                    'call_mode': getattr(session, 'call_mode', 'unknown'),
                    'parent_verified': session.education_state.get('parent_verified', False),
                    'exam_interest': session.education_state.get('exam_interest', ''),
                    'student_class': session.education_state.get('student_class', ''),
                    'conversion_probability': session.estimate_conversion_probability()
                } for session in sessions
            ]
        }
    
    def update_attempt_count(self):
        """Update attempt counter and related metrics"""
        self.attempts += 1
        print(f"📈 Attempt #{self.attempts}")
    
    def add_cost(self, cost: float, description: str = ""):
        """Add cost to total call cost"""
        self.total_cost += cost
        if description:
            print(f"💰 Cost added: ${cost:.4f} ({description}) - Total: ${self.total_cost:.4f}")
        else:
            print(f"💰 Cost added: ${cost:.4f} - Total: ${self.total_cost:.4f}")
    
    def get_call_duration(self):
        """Get call duration in seconds"""
        return time.time() - self.start_time
    
    # ================= INTENT TRACKING =================
    
    def track_intent_repetition(self, intent):
        """Track intent repetition for escalation logic"""
        
        # Add to history
        self.intent_history.append(intent)
        
        # Update repeat counts
        if intent in self.repeat_counts:
            self.repeat_counts[intent] += 1
        else:
            self.repeat_counts[intent] = 1
        
        # Track consecutive same intent
        if self.last_intent == intent:
            self.consecutive_same_intent += 1
        else:
            self.consecutive_same_intent = 1
            
        self.last_intent = intent
        
        print(f"🔄 Intent tracking: {intent} (Count: {self.repeat_counts[intent]}, Consecutive: {self.consecutive_same_intent})")
    
    def should_escalate(self):
        """🔧 Smart escalation logic for education flow"""
        
        # 🎓 EDUCATION FLOW PROTECTION: Don't escalate during active conversation
        if self.step in ["qualification", "interested_response", "guidance_offer"]:
            # Only escalate if customer is clearly refusing
            if self.last_intent == 'negative':
                print(f"⚠️ Education flow escalation: Customer refusing")
                return True
            # Give more attempts during education flow
            if self.attempts >= 8:
                print(f"⚠️ Education flow escalation: Too many attempts ({self.attempts})")
                return True
            return False
        
        # Rule 0: Immediate escalation for call termination
        if self.last_intent == 'negative':
            print(f"⚠️ Immediate escalation: Customer wants to end call")
            return True
        
        # Rule 1: Same intent repeated 4+ times consecutively
        if self.consecutive_same_intent >= 4:
            print(f"⚠️ Escalation triggered: Same intent '{self.last_intent}' repeated {self.consecutive_same_intent} times")
            return True
        
        # Rule 2: Any single intent repeated 5+ times total
        for intent, count in self.repeat_counts.items():
            if count >= 5:
                print(f"⚠️ Escalation triggered: Intent '{intent}' used {count} times total")
                return True
        
        # Rule 3: Too many total attempts
        if self.attempts >= 8:
            print(f"⚠️ Escalation triggered: Too many attempts ({self.attempts})")
            return True
        
        return False
    
    def get_intent_confidence(self, user_input, intent):
        """Calculate confidence score for classified intent"""
        
        if intent == 'unknown':
            return 0.0
        
        # Simple confidence based on direct matches
        user_input_lower = user_input.lower().strip()
        
        # High confidence patterns for common intents
        high_confidence_patterns = {
            'parent_confirmed': ['हां जी', 'हाँ जी', 'जी हां', 'yes'],
            'negative': ['नहीं चाहिए', 'not interested', 'call end करो'],
            'positive': ['हां', 'ठीक है', 'अच्छा', 'चाहिए']
        }
        
        patterns = high_confidence_patterns.get(intent, [])
        
        if not patterns:
            return 0.7  # Default confidence for classified intents
        
        for pattern in patterns:
            if pattern in user_input_lower:
                return 1.0  # Perfect match
            
            # Fuzzy matching
            similarity = SequenceMatcher(None, pattern, user_input_lower).ratio()
            if similarity >= 0.8:
                return similarity
        
        return 0.5  # Medium confidence
    
    # ================= EDUCATION STATE MANAGEMENT =================
    
    def update_education_state(self, intent, user_input):
        """🎓 Update education state based on classified intent"""
        
        # Parent verification
        if intent == 'parent_confirmed':
            self.education_state['parent_verified'] = True
            self.education_state['decision_maker'] = 'parent'
        elif intent == 'student_speaking':
            self.education_state['decision_maker'] = 'student'
        
        # Class information updates
        if intent in ['class_10th', 'class_11th', 'class_12th', 'drop_year']:
            self.education_state['student_class'] = intent.replace('class_', '')
            print(f"✅ IMMEDIATE UPDATE: Student class set to {self.education_state['student_class']}")
        
        # Exam interest updates
        if intent == 'jee_interested':
            self.education_state['exam_interest'] = 'jee'
            print(f"✅ IMMEDIATE UPDATE: Exam interest set to JEE")
        elif intent == 'neet_interested':
            self.education_state['exam_interest'] = 'neet'
            print(f"✅ IMMEDIATE UPDATE: Exam interest set to NEET")
        elif intent == 'both_confused':
            self.education_state['exam_interest'] = 'both'
            print(f"✅ IMMEDIATE UPDATE: Exam interest set to both")
        elif intent == 'not_planning':
            self.education_state['exam_interest'] = 'none'
            print(f"✅ IMMEDIATE UPDATE: Exam interest set to none")
        
        # Preparation status updates
        if intent == 'preparation_started':
            self.education_state['preparation_status'] = 'started'
            print(f"✅ IMMEDIATE UPDATE: Preparation status set to started")
        elif intent == 'preparation_planning':
            self.education_state['preparation_status'] = 'planning'
            print(f"✅ IMMEDIATE UPDATE: Preparation status set to planning")
        elif intent == 'not_started':
            self.education_state['preparation_status'] = 'not_started'
            print(f"✅ IMMEDIATE UPDATE: Preparation status set to not_started")
        
        # Interest level updates
        if intent == 'highly_interested':
            self.education_state['interest_level'] = 'high'
            self.education_state['guidance_requested'] = True
        elif intent == 'maybe_interested':
            self.education_state['interest_level'] = 'medium'
        elif intent == 'need_information':
            self.education_state['interest_level'] = 'medium'
            self.education_state['guidance_requested'] = True
        elif intent in ['negative', 'not_interested']:
            self.education_state['interest_level'] = 'none'
        
        # Track objections
        objection_intents = ['fee_concern', 'already_coaching', 'too_early', 
                            'family_decision', 'quality_doubt', 'time_constraint']
        if intent in objection_intents and intent not in self.education_state['objections_raised']:
            self.education_state['objections_raised'].append(intent)
        
        # Calculate lead score
        self.calculate_lead_score()
        
        print(f"🎓 Education state updated: {self.education_state}")
    
    def calculate_lead_score(self):
        """🔧 Calculate lead score based on education state"""
        score = 0
        
        # Parent verification bonus
        if self.education_state['parent_verified']:
            score += 15
        
        # Class-based scoring
        class_scores = {'11th': 25, '12th': 20, '10th': 15, 'drop': 10}
        if self.education_state['student_class'] in class_scores:
            score += class_scores[self.education_state['student_class']]
        
        # Exam interest scoring
        exam_scores = {'jee': 20, 'neet': 20, 'both': 15, 'none': 0}
        if self.education_state['exam_interest'] in exam_scores:
            score += exam_scores[self.education_state['exam_interest']]
        
        # Interest level scoring
        interest_scores = {'high': 25, 'medium': 15, 'low': 5, 'none': 0}
        if self.education_state['interest_level'] in interest_scores:
            score += interest_scores[self.education_state['interest_level']]
        
        # Preparation status bonus
        prep_scores = {'started': 10, 'planning': 5, 'not_started': 0}
        if self.education_state['preparation_status'] in prep_scores:
            score += prep_scores[self.education_state['preparation_status']]
        
        # Coaching status consideration
        if self.education_state['coaching_status'] == 'enrolled':
            score -= 5  # Already has coaching, but still potential
        
        # Guidance request bonus
        if self.education_state['guidance_requested']:
            score += 15
        
        # Objection penalties
        score -= len(self.education_state['objections_raised']) * 3
        
        # Ensure score is between 0-100
        self.education_state['lead_score'] = max(0, min(100, score))
    
    def reset_education_state(self):
        """Reset education state to initial values"""
        self.education_state = {
            'parent_verified': False,
            'student_class': '',
            'exam_interest': '',
            'preparation_status': '',
            'coaching_status': '',
            'interest_level': '',
            'decision_maker': '',
            'guidance_requested': False,
            'demo_class_interest': False,
            'whatsapp_consent': False,
            'objections_raised': [],
            'follow_up_needed': False,
            'lead_score': 0
        }
    
    # ================= AUDIO STATE MANAGEMENT =================
    
    def set_audio_playing(self, filename: str):
        """Set audio as currently playing"""
        self.audio_state['playing'] = True
        self.audio_state['current_file'] = filename
        self.audio_state['interrupted'] = False
    
    def set_audio_stopped(self):
        """Set audio as stopped"""
        self.audio_state['playing'] = False
        self.audio_state['current_file'] = None
        self.audio_state['customer_speaking'] = False
    
    def handle_interruption(self, partial_text: str):
        """Handle customer interruption"""
        if self.audio_state['playing']:
            self.audio_state['interrupted'] = True
            self.audio_state['customer_speaking'] = True
            self.audio_state['interruption_count'] += 1
            
            print(f"⚡ Interruption #{self.audio_state['interruption_count']}: '{partial_text}'")
            
            # Log the interruption
            self.responses.append(f"[INTERRUPTED: {partial_text}]")
    
    # ================= UTILITY METHODS =================
    
    def fuzzy_match_intent(self, user_input, patterns, threshold=0.6):
        """🔧 Fuzzy matching for STT errors and variations"""
        user_input_lower = user_input.lower().strip()
        
        for pattern in patterns:
            # Direct match first (highest priority)
            if pattern in user_input_lower:
                return True
            
            # Fuzzy matching for STT errors
            similarity = SequenceMatcher(None, pattern, user_input_lower).ratio()
            if similarity >= threshold:
                print(f"🎯 Fuzzy match: '{user_input_lower}' → '{pattern}' (score: {similarity:.2f})")
                return True
        
        return False
    
    def get_conversation_progress(self):
        """📊 Get conversation progress percentage"""
        progress_map = {
            'opening': 0.2,
            'introduction': 0.4,
            'qualification': 0.6,
            'interested_response': 0.8,
            'objection_handling': 0.7,
            'closing': 1.0
        }
        return progress_map.get(self.step, 0.0)
    
    def estimate_conversion_probability(self):
        """🔧 Estimate conversion probability based on education state"""
        base_prob = self.education_state['lead_score'] / 100
        
        # Adjust based on factors
        if self.education_state['parent_verified']:
            base_prob += 0.1
        if self.education_state['guidance_requested']:
            base_prob += 0.15
        if self.education_state['exam_interest'] in ['jee', 'neet']:
            base_prob += 0.1
        if self.education_state['student_class'] in ['11th', '12th']:
            base_prob += 0.1
        if len(self.education_state['objections_raised']) == 0:
            base_prob += 0.1
        
        return min(base_prob, 1.0)
    
    def get_lead_category(self):
        """Categorize lead based on score"""
        score = self.education_state['lead_score']
        if score >= 80:
            return 'hot'
        elif score >= 60:
            return 'warm'
        elif score >= 40:
            return 'cold'
        else:
            return 'no_lead'
    
    # ================= CALL SUMMARY =================
    
    def get_call_summary(self):
        """📊 Get comprehensive call summary for analytics"""
        return {
            'call_sid': self.call_sid,
            'from_number': self.from_number,
            'call_mode': self.call_mode,
            'total_attempts': self.attempts,
            'total_cost': self.total_cost,
            'call_duration': self.get_call_duration(),
            'final_step': self.step,
            'escalation_triggered': self.escalation_triggered,
            'intent_history': self.intent_history,
            'repeat_counts': self.repeat_counts,
            'last_intent': self.last_intent,
            'consecutive_same_intent': self.consecutive_same_intent,
            'audio_state': self.audio_state,
            'education_state': self.education_state,
            'responses': self.responses,
            'conversation_progress': self.get_conversation_progress(),
            'conversion_probability': self.estimate_conversion_probability(),
            'lead_category': self.get_lead_category()
        }
    
    # ================= DEBUGGING & MONITORING =================
    
    def debug_conversation_state(self):
        """🔍 Print detailed conversation state for debugging"""
        print("\n" + "="*50)
        print("🔍 DETAILED CONVERSATION DEBUG")
        print("="*50)
        
        print(f"📞 Call Info:")
        print(f"   Call SID: {self.call_sid}")
        print(f"   From: {self.from_number}")
        print(f"   Mode: {self.call_mode}")
        print(f"   Duration: {self.get_call_duration():.1f} seconds")
        
        print(f"\n🎯 Conversation Flow:")
        print(f"   Current Step: {self.step}")
        print(f"   Total Attempts: {self.attempts}")
        print(f"   Last Intent: {self.last_intent}")
        print(f"   Intent History: {' → '.join(self.intent_history)}")
        print(f"   Consecutive Same: {self.consecutive_same_intent}")
        print(f"   Escalation: {self.escalation_triggered}")
        
        print(f"\n🎓 Education State:")
        for key, value in self.education_state.items():
            print(f"   {key}: {value}")
        
        print(f"\n💰 Cost Analysis:")
        print(f"   Total Cost: ${self.total_cost:.4f}")
        print(f"   Cost per Attempt: ${self.total_cost/max(self.attempts,1):.4f}")
        
        print(f"\n🎵 Audio State:")
        for key, value in self.audio_state.items():
            print(f"   {key}: {value}")
        
        print("="*50 + "\n")
    
    def get_performance_metrics(self):
        """📈 Get performance metrics for this call"""
        return {
            'call_efficiency': {
                'attempts_per_minute': self.attempts / max(self.get_call_duration() / 60, 0.1),
                'cost_per_minute': self.total_cost / max(self.get_call_duration() / 60, 0.1),
                'progress_rate': self.get_conversation_progress() / max(self.attempts, 1)
            },
            'conversation_quality': {
                'intent_diversity': len(set(self.intent_history)) / max(len(self.intent_history), 1),
                'escalation_avoided': not self.escalation_triggered,
                'customer_engagement': len(self.responses) / max(self.attempts, 1)
            },
            'education_effectiveness': {
                'qualification_completeness': self._calculate_qualification_completeness(),
                'objection_rate': len(self.education_state['objections_raised']) / max(self.attempts, 1),
                'conversion_indicators': self._count_conversion_indicators()
            }
        }
    
    def _calculate_qualification_completeness(self):
        """Calculate how complete the qualification process is"""
        required_fields = ['student_class', 'exam_interest', 'preparation_status']
        completed_fields = sum(1 for field in required_fields 
                             if self.education_state.get(field) and self.education_state[field] != '')
        return completed_fields / len(required_fields)
    
    def _count_conversion_indicators(self):
        """Count positive conversion indicators"""
        indicators = 0
        
        if self.education_state.get('parent_verified'):
            indicators += 1
        if self.education_state.get('guidance_requested'):
            indicators += 1
        if self.education_state.get('demo_class_interest'):
            indicators += 1
        if self.education_state.get('whatsapp_consent'):
            indicators += 1
        if self.education_state.get('exam_interest') in ['jee', 'neet']:
            indicators += 1
        if self.education_state.get('student_class') in ['11th', '12th']:
            indicators += 1
        
        return indicators
    
    # ================= CLEANUP & TERMINATION =================
    
    def cleanup_call(self):
        """Clean up call resources and log final state"""
        print(f"🧹 Cleaning up call {self.call_sid}")
        
        # Log final analytics
        print(f"📊 Final Call Stats:")
        print(f"   Duration: {self.get_call_duration():.1f} seconds")
        print(f"   Total Cost: ${self.total_cost:.4f}")
        print(f"   Lead Score: {self.education_state['lead_score']}")
        print(f"   Conversion Probability: {self.estimate_conversion_probability():.2f}")
        
        # Remove from sessions
        BaseHandler.remove_session(self.call_sid)
        
        return True
    
    def force_cleanup_all_sessions(self):
        """Force cleanup of all sessions (admin function)"""
        session_count = len(BaseHandler._sessions)
        BaseHandler._sessions.clear()
        print(f"🧹 Force cleanup: {session_count} sessions removed")
        return session_count

# ================= UTILITY FUNCTIONS =================

def get_active_sessions():
    """Get all active sessions"""
    return BaseHandler._sessions

def get_session_by_number(phone_number):
    """Get session by phone number"""
    for session in BaseHandler._sessions.values():
        if session.from_number == phone_number:
            return session
    return None

def cleanup_old_sessions(max_age_minutes=60):
    """Clean up sessions older than specified minutes"""
    current_time = time.time()
    old_sessions = []
    
    for session_id, session in BaseHandler._sessions.items():
        if (current_time - session.start_time) > (max_age_minutes * 60):
            old_sessions.append(session_id)
    
    for session_id in old_sessions:
        BaseHandler.remove_session(session_id)
    
    print(f"🧹 Cleaned up {len(old_sessions)} old sessions")
    return len(old_sessions)

def get_system_stats():
    """Get overall system statistics"""
    sessions = BaseHandler._sessions
    
    if not sessions:
        return {
            'total_active_calls': 0,
            'average_call_duration': 0,
            'total_system_cost': 0,
            'average_lead_score': 0
        }
    
    total_duration = sum(session.get_call_duration() for session in sessions.values())
    total_cost = sum(session.total_cost for session in sessions.values())
    total_lead_score = sum(session.education_state['lead_score'] for session in sessions.values())
    
    return {
        'total_active_calls': len(sessions),
        'average_call_duration': total_duration / len(sessions),
        'total_system_cost': total_cost,
        'average_lead_score': total_lead_score / len(sessions),
        'sessions_by_step': {
            step: sum(1 for s in sessions.values() if s.step == step)
            for step in ['opening', 'introduction', 'qualification', 'interested_response', 'closing']
        }
    }

# ================= TESTING =================

def test_base_handler():
    """🧪 Test base handler functionality"""
    
    print("🧪 Testing Base Handler")
    print("="*40)
    
    # Create test handler
    handler = BaseHandler("test_123", "+919876543210")
    handler.call_mode = "test"
    
    # Test session management
    assert BaseHandler.get_session("test_123") == handler
    print("✅ Session management working")
    
    # Test intent tracking
    handler.track_intent_repetition('parent_confirmed')
    handler.track_intent_repetition('jee_interested')
    handler.track_intent_repetition('class_11th')
    
    assert len(handler.intent_history) == 3
    assert handler.repeat_counts['parent_confirmed'] == 1
    print("✅ Intent tracking working")
    
    # Test education state updates
    handler.update_education_state('parent_confirmed', 'हां जी')
    handler.update_education_state('jee_interested', 'जेईई में interested हैं')
    handler.update_education_state('class_11th', '11th में है')
    
    assert handler.education_state['parent_verified'] == True
    assert handler.education_state['exam_interest'] == 'jee'
    assert handler.education_state['student_class'] == '11th'
    assert handler.education_state['lead_score'] > 0
    print("✅ Education state management working")
    
    # Test escalation logic
    for _ in range(3):
        handler.track_intent_repetition('clarification_needed')
    
    should_escalate = handler.should_escalate()
    print(f"✅ Escalation logic: {should_escalate}")
    
    # Test call summary
    summary = handler.get_call_summary()
    assert 'call_sid' in summary
    assert 'education_state' in summary
    assert 'conversion_probability' in summary
    print("✅ Call summary generation working")
    
    # Test performance metrics
    metrics = handler.get_performance_metrics()
    assert 'call_efficiency' in metrics
    assert 'conversation_quality' in metrics
    print("✅ Performance metrics working")
    
    # Test session stats (NEW)
    stats = BaseHandler.get_session_stats()
    assert 'total_active_calls' in stats
    assert 'sessions' in stats
    print("✅ Session stats working")
    
    # Test cleanup
    handler.cleanup_call()
    assert BaseHandler.get_session("test_123") is None
    print("✅ Cleanup working")
    
    print("🎉 Base handler test completed successfully!")
    return True

if __name__ == "__main__":
    # Run tests when script is executed directly
    test_base_handler()