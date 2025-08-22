from app.audio_manager import AudioManager
from app.tts_manager import TTSManager
from app.openai_handler import OpenAIHandler
import random

class ResponseHandler:
    # Singleton pattern to prevent duplication
    _instance = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ResponseHandler, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        # Prevent re-initialization
        if ResponseHandler._initialized:
            return
        
        print("🎓 Initializing Unacademy ResponseHandler (singleton)")
        self.audio_manager = AudioManager()
        self.tts_manager = TTSManager()
        self.openai_handler = OpenAIHandler()
        
        # 🆕 EDUCATION LEAD SCORING SYSTEM
        self.lead_scoring = {
            'hot_leads': {
                'intents': ['highly_interested', 'jee_interested', 'neet_interested', 'demo_request'],
                'score': 90,
                'action': 'immediate_callback'
            },
            'warm_leads': {
                'intents': ['maybe_interested', 'need_information', 'both_confused', 'class_10th', 'class_11th', 'class_12th'],
                'score': 70,
                'action': 'guidance_call'
            },
            'cold_leads': {
                'intents': ['drop_year', 'too_early', 'family_decision', 'quality_doubt'],
                'score': 50,
                'action': 'nurture_campaign'
            },
            'objection_leads': {
                'intents': ['fee_concern', 'already_coaching', 'time_constraint'],
                'score': 40,
                'action': 'objection_handling'
            },
            'negative_leads': {
                'intents': ['negative', 'not_planning', 'wrong_person'],
                'score': 10,
                'action': 'polite_closure'
            }
        }
        
        ResponseHandler._initialized = True
        print("✅ Unacademy ResponseHandler singleton initialized")
        
    def get_response(self, intent: str, user_input: str, context: dict) -> dict:
        """
        🎓 EDUCATION: Multi-tier response system for education intents
        """
        
        repeat_count = context.get('repeat_count', 0)
        consecutive_same = context.get('consecutive_same', 0)
        escalation_triggered = context.get('escalation_triggered', False)
        current_step = context.get('step', 'opening')
        education_state = context.get('education_state', {})
        
        print(f"🎯 Education Response for '{intent}' (Repeat: {repeat_count}, Consecutive: {consecutive_same}, Step: {current_step})")
        
        # Priority 1: Handle escalation scenarios first
        if escalation_triggered:
            return self._get_education_escalation_response(intent, context)
        
        # Priority 2: Handle parent verification flow
        if intent in ['parent_confirmed', 'student_speaking', 'wrong_person']:
            return self._get_parent_verification_response(intent, context)
        
        # Priority 3: Handle education-specific step logic
        step_based_response = self._get_education_step_response(intent, current_step, context)
        if step_based_response:
            return step_based_response
        
        # Priority 4: Static Audio for education intents
        if intent in ['jee_interested', 'neet_interested', 'both_confused', 'not_planning',
                     'class_10th', 'class_11th', 'class_12th', 'drop_year',
                     'highly_interested', 'maybe_interested', 'need_information',
                     'fee_concern', 'already_coaching', 'too_early', 'family_decision',
                     'quality_doubt', 'time_constraint', 'positive', 'negative', 'demo_request']:
            return self._get_education_static_audio(intent, context)
        
        # Priority 5: Utility responses for clarity
        elif intent in ['clarification_needed', 'confused']:
            utility_response = self._check_education_utility_response(user_input, context)
            if utility_response:
                return utility_response
        
        # Priority 6: Smart analysis for unknown cases
        if intent in ['unknown', 'confused']:
            return self._get_education_smart_analysis(intent, user_input, context)
        
        # Priority 7: Emergency fallback
        else:
            return self._get_education_fallback_response(intent, user_input)
    
    def calculate_lead_score(self, intent: str, context: dict) -> dict:
        """🎯 Calculate lead score for education prospects"""
        
        education_state = context.get('education_state', {})
        conversation_history = context.get('intent_history', [])
        
        # Base score from intent
        base_score = 30
        for category, data in self.lead_scoring.items():
            if intent in data['intents']:
                base_score = data['score']
                lead_action = data['action']
                break
        else:
            lead_action = 'follow_up'
        
        # Bonus scoring factors
        bonus_score = 0
        
        # Class advancement bonus
        if education_state.get('student_class') in ['class_11th', 'class_12th']:
            bonus_score += 15  # More likely to convert
        
        # Exam interest bonus
        if education_state.get('exam_interest') in ['jee', 'neet']:
            bonus_score += 10
        
        # Multiple positive intents bonus
        positive_intents = ['jee_interested', 'neet_interested', 'highly_interested', 'demo_request']
        positive_count = sum(1 for hist_intent in conversation_history if hist_intent in positive_intents)
        bonus_score += min(positive_count * 5, 20)
        
        # Preparation status bonus
        if education_state.get('preparation_status') == 'just_started':
            bonus_score += 8  # Good opportunity
        
        final_score = min(base_score + bonus_score, 100)
        
        return {
            'score': final_score,
            'category': self._get_lead_category(final_score),
            'action': lead_action,
            'next_followup': self._get_followup_strategy(final_score, intent),
            'notes': f"Base: {base_score}, Bonus: {bonus_score}, Intent: {intent}"
        }
    
    def _get_lead_category(self, score: int) -> str:
        """Get lead category based on score"""
        if score >= 80:
            return 'hot_lead'
        elif score >= 60:
            return 'warm_lead'
        elif score >= 40:
            return 'cold_lead'
        else:
            return 'nurture_lead'
    
    def _get_followup_strategy(self, score: int, intent: str) -> str:
        """Get followup strategy based on score and intent"""
        if score >= 80:
            return 'immediate_expert_callback'
        elif score >= 60:
            return 'guidance_call_within_24hrs'
        elif score >= 40:
            return 'whatsapp_nurture_campaign'
        else:
            return 'periodic_educational_content'
    
    def _get_parent_verification_response(self, intent: str, context: dict) -> dict:
        """Handle parent verification responses"""
        
        print(f"👨‍👩‍👧‍👦 Parent verification for intent: {intent}")
        
        if intent == 'parent_confirmed':
            # Parent confirmed, move to introduction
            intro_url = self.audio_manager.get_audio_url('opening', 'introduction_time')
            if intro_url:
                return {
                    'type': 'audio',
                    'url': intro_url,
                    'source': 'parent_verification',
                    'next_step': 'introduction',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score('parent_confirmed', context)
                }
        
        elif intent == 'student_speaking':
            # Student picked up, ask for parent
            redirect_url = self.audio_manager.get_audio_url('opening', 'student_redirect')
            if redirect_url:
                return {
                    'type': 'audio',
                    'url': redirect_url,
                    'source': 'student_redirect',
                    'next_step': 'opening',  # Stay in opening
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score('student_speaking', context)
                }
        
        elif intent == 'wrong_person':
            # Wrong number response
            wrong_url = self.audio_manager.get_audio_url('utilities', 'wrong_number')
            if wrong_url:
                return {
                    'type': 'audio',
                    'url': wrong_url,
                    'source': 'wrong_number',
                    'next_step': 'closing',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score('wrong_person', context)
                }
        
        # Fallback TTS
        fallback_texts = {
            'parent_confirmed': "हमें थोड़ा सा time चाहिए — बस 1 minute। आज कल कई बच्चे आई-आई-टी जे-ई-ई और NEET जैसे exams की तैयारी कर रहे हैं।",
            'student_speaking': "बेटा, मैं आपके parents से बात करनी थी education के बारे में। क्या आप उन्हें phone दे सकते हैं?",
            'wrong_person': "Sorry जी, शायद गलत number मिल गया। कोई student है घर में?"
        }
        
        return {
            'type': 'text_only',
            'text': fallback_texts.get(intent, "समझा जी।"),
            'source': 'parent_verification_tts',
            'next_step': 'introduction' if intent == 'parent_confirmed' else 'opening',
            'cost': 0.0,
            'lead_data': self.calculate_lead_score(intent, context)
        }
    
    def _get_education_step_response(self, intent: str, current_step: str, context: dict) -> dict:
        """Handle education-specific step logic"""
        
        repeat_count = context.get('repeat_count', 0)
        education_state = context.get('education_state', {})
        
        # After introduction, play main question
        if current_step == "introduction" and repeat_count == 0:
            question_url = self.audio_manager.get_audio_url('opening', 'main_intent_question')
            if question_url:
                print(f"🎓 Playing main intent question")
                return {
                    'type': 'audio',
                    'url': question_url,
                    'source': 'main_question',
                    'next_step': 'qualification',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score('introduction_complete', context)
                }
        
        # Qualification step - ask appropriate questions
        if current_step == "qualification":
            return self._get_qualification_response(intent, education_state, context)
        
        # Interested response step
        if current_step == "interested_response":
            return self._get_interested_flow_response(intent, context)
        
        # Objection handling step
        if current_step == "objection_handling":
            return self._get_objection_response(intent, context)
        
        return None
    
    def _get_qualification_response(self, intent: str, education_state: dict, context: dict) -> dict:
        """Handle qualification questions based on education state"""
        
        # If positive response and need class info
        if intent in ['jee_interested', 'neet_interested', 'both_confused', 'positive'] and not education_state.get('student_class'):
            class_url = self.audio_manager.get_audio_url('qualifying', 'class_inquiry')
            if class_url:
                return {
                    'type': 'audio',
                    'url': class_url,
                    'source': 'class_inquiry',
                    'next_step': 'qualification',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score(intent, context)
                }
        
        # If have class info but need preparation status
        elif education_state.get('student_class') and not education_state.get('preparation_status'):
            prep_url = self.audio_manager.get_audio_url('qualifying', 'preparation_status')
            if prep_url:
                return {
                    'type': 'audio',
                    'url': prep_url,
                    'source': 'preparation_status',
                    'next_step': 'qualification',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score(intent, context)
                }
        
        # If confused about exams, ask preference
        elif education_state.get('exam_interest') == 'both':
            exam_url = self.audio_manager.get_audio_url('qualifying', 'exam_preference')
            if exam_url:
                return {
                    'type': 'audio',
                    'url': exam_url,
                    'source': 'exam_preference',
                    'next_step': 'qualification',
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score(intent, context)
                }
        
        # Move to interested response
        else:
            return {
                'type': 'step_transition',
                'next_step': 'interested_response',
                'cost': 0.0,
                'lead_data': self.calculate_lead_score('qualification_complete', context)
            }
    
    def _get_interested_flow_response(self, intent: str, context: dict) -> dict:
        """Handle interested customer flow"""
        
        lead_data = self.calculate_lead_score(intent, context)
        
        if intent in ['highly_interested', 'need_information', 'positive', 'demo_request']:
            # High interest - offer guidance call
            guidance_url = self.audio_manager.get_audio_url('interested', 'guidance_offer')
            if guidance_url:
                return {
                    'type': 'audio',
                    'url': guidance_url,
                    'source': 'guidance_offer',
                    'next_step': 'closing',
                    'cost': 0.0,
                    'lead_data': lead_data
                }
        
        elif intent == 'maybe_interested':
            # Medium interest - offer demo class
            demo_url = self.audio_manager.get_audio_url('interested', 'demo_class_offer')
            if demo_url:
                return {
                    'type': 'audio',
                    'url': demo_url,
                    'source': 'demo_class_offer',
                    'next_step': 'closing',
                    'cost': 0.0,
                    'lead_data': lead_data
                }
        
        # Default WhatsApp offer
        whatsapp_url = self.audio_manager.get_audio_url('interested', 'whatsapp_details')
        if whatsapp_url:
            return {
                'type': 'audio',
                'url': whatsapp_url,
                'source': 'whatsapp_details',
                'next_step': 'closing',
                'cost': 0.0,
                'lead_data': lead_data
            }
        
        # TTS fallback for interested flow
        interested_texts = {
            'highly_interested': "आप चाहेंगे तो एक expert का free guidance call भी arrange किया जा सकता है। क्या आप interested हैं?",
            'maybe_interested': "Free demo class भी available है। बच्चा देख सकता है कि online classes कैसे होती हैं।",
            'demo_request': "Free demo class arrange कर देते हैं। कब comfortable रहेगा आपके लिए?",
            'default': "WhatsApp पे study material और details भेज देते हैं। Number confirm कर दें।"
        }
        
        return {
            'type': 'text_only',
            'text': interested_texts.get(intent, interested_texts['default']),
            'source': 'interested_flow_tts',
            'next_step': 'closing',
            'cost': 0.0,
            'lead_data': lead_data
        }
    
    def _get_objection_response(self, intent: str, context: dict) -> dict:
        """Handle education objections"""
        
        objection_mapping = {
            'fee_concern': 'fee_concern',
            'already_coaching': 'already_coaching',
            'too_early': 'too_early', 
            'family_decision': 'family_discussion',
            'quality_doubt': 'not_decided',
            'time_constraint': 'time_constraint'
        }
        
        audio_file = objection_mapping.get(intent, 'not_decided')
        objection_url = self.audio_manager.get_audio_url('objections', audio_file)
        
        lead_data = self.calculate_lead_score(intent, context)
        
        if objection_url:
            return {
                'type': 'audio',
                'url': objection_url,
                'source': 'objection_handling',
                'next_step': 'interested_response',  # After handling objection, try interest
                'cost': 0.0,
                'lead_data': lead_data
            }
        
        # TTS fallback for objections
        objection_texts = {
            'fee_concern': "Sir, मैं fees की बात नहीं कर रही हूं। पहले free guidance और demo class available है।",
            'already_coaching': "अच्छा sir, coaching तो good है। बस additional support की बात कर रहे थे।",
            'too_early': "Sir, early preparation better results देता है। Foundation strong करना important है।",
            'family_decision': "बिल्कुल sir, family decision important है। Free guidance call arrange कर सकते हैं।",
            'quality_doubt': "कोई बात नहीं sir। Free demo class try कर सकते हैं।",
            'time_constraint': "Sir, बस 30 second में wrap up कर देती हूं। Important information है।"
        }
        
        return {
            'type': 'text_only',
            'text': objection_texts.get(intent, "समझा जी।"),
            'source': 'objection_tts',
            'next_step': 'interested_response',
            'cost': 0.0,
            'lead_data': lead_data
        }
    
    def _get_education_static_audio(self, intent: str, context: dict) -> dict:
        """Get static audio for education intents"""
        
        repeat_count = context.get('repeat_count', 0)
        consecutive_same = context.get('consecutive_same', 0)
        
        # For repeated intents, try variations first
        if repeat_count >= 2 or consecutive_same >= 2:
            variation_response = self._get_education_variation_response(intent, context)
            if variation_response:
                print(f"🔄 Education variation for '{intent}' (repeat: {repeat_count})")
                return variation_response
        
        # Education audio mapping
        education_audio_mapping = {
            # Educational interest
            'jee_interested': ('qualifying', 'positive_acknowledgment'),
            'neet_interested': ('qualifying', 'positive_acknowledgment'), 
            'both_confused': ('qualifying', 'exam_preference'),
            'not_planning': ('closing', 'polite_closure'),
            
            # Class status
            'class_10th': ('qualifying', 'preparation_status'),
            'class_11th': ('qualifying', 'preparation_status'),
            'class_12th': ('qualifying', 'preparation_status'),
            'drop_year': ('qualifying', 'preparation_status'),
            
            # Interest levels
            'highly_interested': ('interested', 'guidance_offer'),
            'maybe_interested': ('interested', 'demo_class_offer'),
            'need_information': ('interested', 'whatsapp_details'),
            'demo_request': ('interested', 'demo_class_offer'),
            
            # Objections
            'fee_concern': ('objections', 'fee_concern'),
            'already_coaching': ('objections', 'already_coaching'),
            'too_early': ('objections', 'too_early'),
            'family_decision': ('objections', 'family_discussion'),
            'quality_doubt': ('objections', 'not_decided'),
            'time_constraint': ('objections', 'time_constraint'),
            
            # General responses
            'positive': ('qualifying', 'positive_acknowledgment'),
            'negative': ('closing', 'respectful_end')
        }
        
        lead_data = self.calculate_lead_score(intent, context)
        
        if intent in education_audio_mapping:
            category, filename = education_audio_mapping[intent]
            audio_url = self.audio_manager.get_audio_url(category, filename)
            
            if audio_url:
                print(f"✅ Education audio: {category}/{filename}")
                return {
                    'type': 'audio',
                    'url': audio_url,
                    'source': 'education_static_audio',
                    'next_step': self._get_education_next_step(intent, context.get('step')),
                    'cost': 0.0,
                    'lead_data': lead_data
                }
        
        # If specific audio not found, try education fallback
        fallback_response = self._get_education_fallback_audio(intent, context)
        if fallback_response:
            fallback_response['lead_data'] = lead_data
            return fallback_response
        
        # Last resort - education smart analysis
        return self._get_education_smart_analysis('unknown', f"Intent: {intent}", context)
    
    def _get_education_variation_response(self, intent: str, context: dict) -> dict:
        """Get variation responses for repeated education intents"""
        
        repeat_count = context.get('repeat_count', 0)
        
        # Education variation mappings
        education_variation_mapping = {
            'fee_concern': ('utilities', 'clarification'),
            'already_coaching': ('utilities', 'understanding'),
            'too_early': ('utilities', 'acknowledgment'),
            'family_decision': ('closing', 'maybe_later'),
            'quality_doubt': ('interested', 'demo_class_offer'),
            'time_constraint': ('utilities', 'thank_you'),
            'not_planning': ('closing', 'polite_closure'),
            'both_confused': ('interested', 'guidance_offer')
        }
        
        variation_data = education_variation_mapping.get(intent)
        
        if variation_data:
            category, filename = variation_data
            audio_url = self.audio_manager.get_audio_url(category, filename)
            
            if audio_url:
                print(f"✅ Education variation: {category}/{filename}")
                return {
                    'type': 'audio',
                    'url': audio_url,
                    'source': 'education_variation',
                    'next_step': self._get_education_next_step(intent, context.get('step')),
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score(intent, context)
                }
        
        return None
    
    def _get_education_fallback_audio(self, intent: str, context: dict) -> dict:
        """Get fallback audio for missing education files"""
        
        education_fallback_mappings = {
            'fee_concern': ('utilities', 'understanding'),
            'already_coaching': ('utilities', 'acknowledgment'),
            'too_early': ('utilities', 'please_wait'),
            'family_decision': ('closing', 'maybe_later'),
            'quality_doubt': ('utilities', 'clarification'),
            'time_constraint': ('utilities', 'thank_you')
        }
        
        if intent in education_fallback_mappings:
            category, filename = education_fallback_mappings[intent]
            fallback_url = self.audio_manager.get_audio_url(category, filename)
            
            if fallback_url:
                print(f"🔄 Education fallback: {category}/{filename}")
                return {
                    'type': 'audio',
                    'url': fallback_url,
                    'source': 'education_fallback',
                    'next_step': self._get_education_next_step(intent, context.get('step')),
                    'cost': 0.0
                }
        
        return None
    
    def _check_education_utility_response(self, user_input: str, context: dict) -> dict:
        """Check utility responses for education context"""
        
        user_lower = user_input.lower()
        
        # Education-specific clarification patterns
        education_clarification_patterns = [
            'समझ नहीं आया', 'repeat करो', 'दोबारा बोलो', 'सुनाई नहीं दिया',
            'clear नहीं सुना', 'फिर से बताओ', 'क्या कहा', 'कहां पर'
        ]
        
        if any(pattern in user_lower for pattern in education_clarification_patterns):
            clarification_url = self.audio_manager.get_audio_url('utilities', 'clarification')
            if clarification_url:
                print(f"🎓 Education utility: clarification")
                return {
                    'type': 'audio',
                    'url': clarification_url,
                    'source': 'education_utility',
                    'next_step': context.get('step', 'qualification'),
                    'cost': 0.0,
                    'lead_data': self.calculate_lead_score('clarification_needed', context)
                }
        
        return None
    
    def _get_education_smart_analysis(self, intent: str, user_input: str, context: dict) -> dict:
        """Smart analysis for education context"""
        
        print(f"🧠 Education smart analysis for: {intent}")
        
        # Step 1: OpenAI analysis for education context
        analyzed_intent = self.openai_handler.analyze_user_intent(user_input, context)
        
        if analyzed_intent:
            print(f"🎯 Education analyzed intent: {analyzed_intent}")
            
            # Step 2: Check if analyzed intent matches education static audio
            matched_education_intent = self._check_education_static_match(analyzed_intent, user_input)
            
            if matched_education_intent:
                print(f"✅ Matched to education intent: {matched_education_intent}")
                return self._get_education_static_audio(matched_education_intent, context)
        
        # Step 3: Education-specific responses
        specific_response = self._get_education_specific_response(user_input, context)
        if specific_response:
            return specific_response
        
        # Step 4: Education TTS fallback
        return self._get_education_tts_response(user_input, context)
    
    def _check_education_static_match(self, analyzed_intent: str, user_input: str) -> str:
        """Check education static bucket matches"""
        
        user_lower = user_input.lower()
        
        # Education-specific pattern matching
        if any(phrase in user_lower for phrase in ['engineering', 'इंजीनियरिंग', 'iit', 'आईआईटी', 'जे ई ई']):
            return 'jee_interested'
        elif any(phrase in user_lower for phrase in ['doctor', 'डॉक्टर', 'medical', 'मेडिकल', 'neet', 'नीट']):
            return 'neet_interested'
        elif any(phrase in user_lower for phrase in ['demo', 'डेमो', 'trial', 'ट्रायल', 'free class']):
            return 'demo_request'
        elif any(phrase in user_lower for phrase in ['10th', 'दसवीं', 'class 10']):
            return 'class_10th'
        elif any(phrase in user_lower for phrase in ['11th', 'ग्यारहवीं', 'class 11']):
            return 'class_11th'
        elif any(phrase in user_lower for phrase in ['12th', 'बारहवीं', 'class 12']):
            return 'class_12th'
        elif any(phrase in user_lower for phrase in ['coaching', 'कोचिंग', 'tuition', 'ट्यूशन']):
            return 'already_coaching'
        elif any(phrase in user_lower for phrase in ['fees', 'फीस', 'expensive', 'महंगा']):
            return 'fee_concern'
        elif any(phrase in user_lower for phrase in ['family', 'फैमिली', 'parents', 'पैरेंट्स']):
            return 'family_decision'
        
        # Analysis to education intent mapping
        education_analysis_mapping = {
            'educational_interest_engineering': 'jee_interested',
            'educational_interest_medical': 'neet_interested',
            'educational_interest_both': 'both_confused',
            'educational_interest_none': 'not_planning',
            'class_status_10th': 'class_10th',
            'class_status_11th': 'class_11th',
            'class_status_12th': 'class_12th',
            'class_status_drop': 'drop_year',
            'high_interest_guidance': 'highly_interested',
            'medium_interest_demo': 'maybe_interested',
            'demo_class_request': 'demo_request',
            'information_request': 'need_information',
            'financial_concern': 'fee_concern',
            'existing_coaching': 'already_coaching',
            'timing_concern': 'too_early',
            'family_consultation': 'family_decision',
            'quality_concern': 'quality_doubt',
            'time_constraint': 'time_constraint',
            'positive_response': 'positive',
            'negative_response': 'negative'
        }
        
        return education_analysis_mapping.get(analyzed_intent, None)
    
    def _get_education_specific_response(self, user_input: str, context: dict) -> dict:
        """Handle specific education scenarios"""
        
        user_lower = user_input.lower()
        
        education_scenarios = [
            {
                'patterns': ['guidance call', 'expert call', 'counselor', 'काउंसलर'],
                'response': ('interested', 'guidance_offer'),
                'next_step': 'closing'
            },
            {
                'patterns': ['demo class', 'free class', 'trial', 'ट्रायल'],
                'response': ('interested', 'demo_class_offer'),
                'next_step': 'closing'
            },
            {
                'patterns': ['whatsapp', 'व्हाट्सऐप', 'details', 'material'],
                'response': ('interested', 'whatsapp_details'),
                'next_step': 'closing'
            },
            {
                'patterns': ['future में', 'बाद में call', 'later contact'],
                'response': ('closing', 'maybe_later'),
                'next_step': 'closing'
            }
        ]
        
        for scenario in education_scenarios:
            if any(pattern in user_lower for pattern in scenario['patterns']):
                category, filename = scenario['response']
                audio_url = self.audio_manager.get_audio_url(category, filename)
                
                if audio_url:
                    print(f"✅ Education specific: {category}/{filename}")
                    return {
                        'type': 'audio',
                        'url': audio_url,
                        'source': 'education_specific',
                        'next_step': scenario['next_step'],
                        'cost': 0.0,
                        'lead_data': self.calculate_lead_score('specific_request', context)
                    }
        
        return None
    
    def _get_education_tts_response(self, user_input: str, context: dict) -> dict:
        """Generate education-specific TTS responses"""
        
        # Education-focused generic responses
        education_responses = [
            "समझा जी। आपके बच्चे के लिए free guidance call arrange कर सकते हैं। बहुत helpful होगा।",
            "जी हाँ। Expert से बात करके proper guidance मिल जाएगा। Free में available है।",
            "बिल्कुल। Demo class भी free में try कर सकते हैं। बच्चा देख सकता है कि कैसे होता है।",
            "कोई बात नहीं। WhatsApp पे study material भेज देते हैं। Future में जरूरत हो तो contact कर सकते हैं।"
        ]
        
        education_text = random.choice(education_responses)
        
        # Generate TTS for education response
        tts_filename = f"education_{hash(user_input) % 1000}"
        tts_url = self.tts_manager.generate_audio(education_text, tts_filename)
        
        return {
            'type': 'tts',
            'text': education_text,
            'url': tts_url,
            'source': 'education_tts',
            'next_step': 'closing',
            'cost': 0.036,
            'lead_data': self.calculate_lead_score('unknown_tts', context)
        }
    
    def _get_education_escalation_response(self, intent: str, context: dict) -> dict:
        """Get escalation responses for education context"""
        
        print(f"🚨 Education escalation for: {intent}")
        
        # Education escalation responses
        if intent in ['negative', 'not_interested']:
            escalation_file = 'respectful_end'
            escalation_text = "समझा सर। आपका दिन शुभ हो।"
        
        elif intent in ['fee_concern', 'already_coaching', 'too_early']:
            escalation_file = 'maybe_later'
            escalation_text = "कोई problem नहीं sir। Agar future में interest हो तो contact कर सकते हैं।"
        
        else:
            escalation_file = 'polite_closure'
            escalation_text = "कोई बात नहीं जी, सिर्फ संपर्क करने के लिए call किया था। धन्यवाद आपका समय देने के लिए।"
        
        escalation_url = self.audio_manager.get_audio_url('closing', escalation_file)
        
        lead_data = self.calculate_lead_score(intent, context)
        
        if escalation_url:
            return {
                'type': 'audio',
                'url': escalation_url,
                'source': 'education_escalation',
                'next_step': 'closing',
                'cost': 0.0,
                'lead_data': lead_data
            }
        
        # Fallback to text
        return {
            'type': 'text_only',
            'text': escalation_text,
            'source': 'education_escalation_fallback',
            'next_step': 'closing',
            'cost': 0.0,
            'lead_data': lead_data
        }
    
    def _get_education_fallback_response(self, intent: str, user_input: str) -> dict:
        """Get emergency fallback for education context"""
        
        print(f"📢 Education emergency fallback for: {intent}")
        
        # Education-focused fallback
        fallback_text = "समझा जी। आपके बच्चे के education के लिए free guidance available है। Interested हैं तो बताइए।"
        
        return {
            'type': 'text_only',
            'text': fallback_text,
            'source': 'education_emergency_fallback',
            'next_step': 'closing',
            'cost': 0.0,
            'lead_data': self.calculate_lead_score('emergency_fallback', {'education_state': {}})
        }
    
    def _get_education_next_step(self, intent: str, current_step: str) -> str:
        """Get next step for education conversation flow"""
        
        # Education step progression mapping
        education_step_mapping = {
            'parent_confirmed': 'introduction',
            'student_speaking': 'opening',  # Stay in opening
            'wrong_person': 'closing',
            
            'jee_interested': 'qualification',
            'neet_interested': 'qualification',
            'both_confused': 'qualification',
            'not_planning': 'closing',
            
            'class_10th': 'interested_response',
            'class_11th': 'interested_response',
            'class_12th': 'interested_response',
            'drop_year': 'interested_response',
            
            'highly_interested': 'closing',
            'maybe_interested': 'closing',
            'demo_request': 'closing',
            'need_information': 'closing',
            
            'fee_concern': 'objection_handling',
            'already_coaching': 'objection_handling',
            'too_early': 'objection_handling',
            'family_decision': 'objection_handling',
            'quality_doubt': 'objection_handling',
            'time_constraint': 'objection_handling',
            
            'positive': 'interested_response',
            'negative': 'closing'
        }
        
        # Get next step based on intent
        next_step = education_step_mapping.get(intent, current_step)
        
        # Special logic for progression
        if current_step == 'qualification' and intent in ['jee_interested', 'neet_interested', 'both_confused']:
            return 'qualification'  # Stay in qualification for more info
        elif current_step == 'objection_handling' and intent in ['positive', 'maybe_interested']:
            return 'interested_response'  # Move to interest after handling objection
        
        return next_step