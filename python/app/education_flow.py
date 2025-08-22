# 🎓 Fixed Education Flow - Handle Information Requests
# app/education_flow.py

from typing import Dict, List, Optional, Any

class EducationFlow:
    """
    🎓 FIXED Education conversation flow manager
    
    NEW: Proper handling of information_request intent
    """
    
    def __init__(self):
        """Initialize education flow manager"""
        print("🎓 EducationFlow initialized")
    
    def handle_education_flow(self, intent, user_input, call_handler):
        """🎓 FIXED: Main education conversation flow controller"""
        
        print(f"🎓 Education Flow Handler - Intent: {intent}, Step: {call_handler.step}")
        
        # Step 1: Parent Verification
        if call_handler.step == "opening":
            return self._handle_parent_verification(intent, call_handler)
        
        # Step 2: Educational Interest Inquiry
        elif call_handler.step == "introduction":
            return self._handle_educational_interest(intent, call_handler)
        
        # Step 3: Qualification Questions
        elif call_handler.step == "qualification":
            return self._handle_qualification_questions(intent, call_handler)
        
        # Step 4: Interest-based Response
        elif call_handler.step == "interested_response":
            return self._handle_interested_response(intent, call_handler)
        
        # Step 5: Objection Handling
        elif call_handler.step == "objection_handling":
            return self._handle_objection_response(intent, call_handler)
        
        # Default handling
        else:
            return self._handle_default_response(intent, call_handler)
    
    def _handle_parent_verification(self, intent, handler):
        """🔧 FIXED: Handle parent verification step with information_request"""
        
        if intent == 'parent_confirmed':
            # Parent confirmed, move to introduction
            success = handler.play_response(
                'opening', 'introduction_time',
                fallback_text="हमें थोड़ा सा time चाहिए — बस 1 minute। आज कल कई बच्चे आई-आई-टी जे-ई-ई और NEET जैसे exams की तैयारी कर रहे हैं।"
            )
            
            if success:
                handler.step = "introduction"
                handler.education_state['parent_verified'] = True
                self._update_lead_score(handler, 'parent_verified', 10)
                return True
            return False
        
        # 🔧 FIXED: Handle information_request during opening
        elif intent == 'information_request':
            # Customer asking what this call is about
            success = handler.play_response(
                'opening', 'education_purpose',
                fallback_text="जी नमस्ते! मैं Unacademy से प्रिया बोल रही हूं। आपके बच्चे के education के बारे में बात करनी थी - JEE, NEET की preparation के लिए free guidance available है।"
            )
            
            if success:
                # Stay in opening step for parent confirmation
                return True
            return False
                
        elif intent == 'student_speaking':
            # Student picked up, ask for parent
            success = handler.play_response(
                'opening', 'student_redirect',
                fallback_text="बेटा, मैं आपके parents से बात करनी थी education के बारे में। क्या आप उन्हें phone दे सकते हैं?"
            )
            return success
            
        elif intent == 'wrong_person':
            # Wrong number
            success = handler.play_response(
                'utilities', 'wrong_number',
                fallback_text="Sorry जी, शायद गलत number मिल गया। कोई student है घर में?"
            )
            handler.step = "closing"
            return success
            
        elif intent == 'negative':
            # Not interested, end call
            handler.step = "closing"
            return False
            
        elif intent == 'positive':
            # General positive response during opening - ask for clarification
            success = handler.play_response(
                'utilities', 'clarification',
                fallback_text="क्या आप पढ़ने वाले बच्चे के parents बोल रहे हैं?"
            )
            return success
            
        else:
            # Unclear response, clarify
            success = handler.play_response(
                'utilities', 'clarification',
                fallback_text="क्या आप repeat कर सकते हैं? Clear नहीं सुना।"
            )
            return success
    
    def _handle_educational_interest(self, intent, handler):
        """🔧 FIXED: Handle educational interest inquiry with information_request"""
        
        # 🔧 FIXED: Handle information_request during introduction
        if intent == 'information_request':
            # Customer still asking about purpose - explain more clearly
            success = handler.play_response(
                'opening', 'detailed_purpose',
                fallback_text="जी, हम Unacademy से हैं। आपके बच्चे के लिए JEE और NEET की free guidance और demo classes available हैं। बस यह जानना चाहते थे कि क्या आप interested हैं?"
            )
            return success
        
        # Check if we need to ask main question
        elif handler.step == "introduction" and handler.attempts <= 2 and intent not in ['jee_interested', 'neet_interested', 'both_confused', 'positive', 'not_planning']:
            success = handler.play_response(
                'opening', 'main_intent_question',
                fallback_text="हम बस समझना चाहते हैं क्या पढ़ने वाले बच्चे का भी आगे चल कर इन exams के लिए plan कर रहे हैं?"
            )
            return success
        
        # Process response to main question
        elif intent in ['jee_interested', 'neet_interested', 'both_confused', 'positive']:
            success = handler.play_response(
                'qualifying', 'positive_acknowledgment',
                fallback_text="बहुत अच्छा जी, आपके जवाब के लिए धन्यवाद।"
            )
            
            if success:
                handler.step = "qualification"
                self._process_exam_interest(handler, intent)
                return True
            return False
                
        elif intent == 'not_planning':
            success = handler.play_response(
                'closing', 'polite_closure',
                fallback_text="कोई बात नहीं जी, सिर्फ संपर्क करने के लिए call किया था। धन्यवाद आपका समय देने के लिए।"
            )
            handler.step = "closing"
            return success
            
        elif intent in ['fee_concern', 'already_coaching', 'too_early', 'family_decision', 'quality_doubt']:
            self._record_objection(handler, intent)
            handler.step = "objection_handling"
            return self._handle_objection_response(intent, handler)
        
        elif intent == 'need_information':
            # Customer wants more details about courses/process
            success = handler.play_response(
                'interested', 'course_details',
                fallback_text="JEE और NEET दोनों के लिए complete courses हैं। Expert teachers, study material, और regular tests। Free demo class भी try कर सकते हैं।"
            )
            return success
            
        else:
            success = handler.play_response(
                'utilities', 'understanding',
                fallback_text="समझा जी।"
            )
            return success
    
    def _handle_qualification_questions(self, intent, handler):
        """🚀 FIXED: Handle qualification questions with information_request"""
        
        # 🔧 FIXED: Handle information_request during qualification
        if intent == 'information_request':
            # Customer asking about qualification process
            success = handler.play_response(
                'qualifying', 'process_explanation',
                fallback_text="जी, हमें बस यह जानना है कि बच्चा कौन सी class में है और कैसी preparation चल रही है। इससे proper guidance दे सकेंगे।"
            )
            return success
        
        print(f"🎓 QUALIFICATION: Class: {handler.education_state['student_class']}, Prep: {handler.education_state['preparation_status']}, Exam: {handler.education_state['exam_interest']}")
        
        # Process the current intent
        self._process_qualification_intent(handler, intent)
        
        # Check completion status
        missing_info = []
        
        if not handler.education_state['student_class']:
            missing_info.append('class')
        if not handler.education_state['preparation_status']:
            missing_info.append('preparation')
        if handler.education_state['exam_interest'] == 'both':
            missing_info.append('exam_preference')
        
        # If all info collected, move to interested response
        if not missing_info:
            print("✅ QUALIFICATION COMPLETE: Moving to interested_response")
            handler.step = "interested_response"
            self._calculate_final_lead_score(handler)
            return self._handle_interested_response('positive', handler)
        
        # Ask for missing information
        if 'class' in missing_info:
            success = handler.play_response(
                'qualifying', 'class_inquiry',
                fallback_text="क्या पढ़ने वाले बच्चे अभी कौनसी class में है? 10th, 11th, 12th या drop year?"
            )
            return success
        
        elif 'preparation' in missing_info:
            success = handler.play_response(
                'qualifying', 'preparation_status',
                fallback_text="और अभी तैयारी शुरू की है या अभी सोच रहे हैं?"
            )
            return success
        
        elif 'exam_preference' in missing_info:
            success = handler.play_response(
                'qualifying', 'exam_preference',  
                fallback_text="IIT JEE ka plan है या NEET का, या अभी clear नहीं है?"
            )
            return success
        
        else:
            # Safety net
            handler.step = "interested_response"
            return self._handle_interested_response('positive', handler)
    
    def _handle_interested_response(self, intent, handler):
        """🔧 FIXED: Handle interested customer responses with information_request"""
        
        # 🔧 FIXED: Handle information_request during interested_response
        if intent == 'information_request':
            # Customer asking about guidance/demo details
            success = handler.play_response(
                'interested', 'guidance_details',
                fallback_text="Free guidance call में expert आपके बच्चे के लिए proper roadmap बनाएंगे। Demo class में actual teaching style देख सकते हैं।"
            )
            return success
        
        elif intent in ['highly_interested', 'need_information', 'positive']:
            success = handler.play_response(
                'interested', 'guidance_offer',
                fallback_text="आप चाहेंगे तो एक expert का free guidance call भी arrange किया जा सकता है। क्या आप interested हैं, या WhatsApp पे details भेज दें?"
            )
            
            if success:
                handler.education_state['guidance_requested'] = True
                self._update_lead_score(handler, 'guidance_requested', 20)
                return True
            return False
                
        elif intent == 'maybe_interested':
            success = handler.play_response(
                'interested', 'demo_class_offer',
                fallback_text="Free demo class भी available है। बच्चा देख सकता है कि online classes कैसे होती हैं। Interested हैं?"
            )
            
            if success:
                handler.education_state['demo_class_interest'] = True
                self._update_lead_score(handler, 'demo_interest', 15)
                return True
            return False
                
        elif intent == 'guidance_accepted':
            success = handler.play_response(
                'interested', 'guidance_confirmation',
                fallback_text="Perfect! हमारे expert आपसे contact करेंगे। आपका cooperation के लिए धन्यवाद।"
            )
            
            if success:
                handler.education_state['guidance_requested'] = True
                handler.education_state['follow_up_needed'] = True
                self._update_lead_score(handler, 'guidance_accepted', 25)
                handler.step = "closing"
                return True
            return False
                
        elif intent == 'whatsapp_accepted':
            success = handler.play_response(
                'interested', 'whatsapp_confirmation',
                fallback_text="बहुत अच्छा जी। WhatsApp पे study materials भेज देंगे। धन्यवाद।"
            )
            
            if success:
                handler.education_state['whatsapp_consent'] = True
                self._update_lead_score(handler, 'whatsapp_consent', 10)
                handler.step = "closing"
                return True
            return False
        
        else:
            success = handler.play_response(
                'interested', 'whatsapp_details',
                fallback_text="WhatsApp पे study material और details भेज देते हैं। Number confirm कर दें।"
            )
            
            if success:
                handler.education_state['whatsapp_consent'] = True
                self._update_lead_score(handler, 'whatsapp_consent', 10)
                handler.step = "closing"
                return True
            return False
    
    def _handle_objection_response(self, intent, handler):
        """🔧 FIXED: Handle various objections with information_request"""
        
        # 🔧 FIXED: Handle information_request during objection_handling
        if intent == 'information_request':
            # Customer asking about objection handling details
            success = handler.play_response(
                'objections', 'general_explanation',
                fallback_text="जी, हम सिर्फ यह समझना चाहते हैं कि कैसे आपके बच्चे की help कर सकते हैं। कोई pressure नहीं है।"
            )
            return success
        
        objection_mapping = {
            'fee_concern': ('fee_concern', "Sir, मैं fees की बात नहीं कर रही हूं। पहले free guidance और demo class available है। उसके बाद आप decide कर सकते हैं।"),
            'already_coaching': ('already_coaching', "अच्छा sir, coaching तो good है। बस confirm कर रहे थे कि preparation में कोई additional support चाहिए या नहीं।"),
            'too_early': ('too_early', "Sir, early preparation better results देता है। Foundation strong करना important है time रहते।"),
            'family_decision': ('family_discussion', "बिल्कुल sir, family decision important है। Free guidance call arrange कर देते हैं, family के साथ discuss कर सकते हैं।"),
            'quality_doubt': ('not_decided', "कोई बात नहीं sir। Career guidance free है, options समझ आ जाएंगे।"),
            'time_constraint': ('time_constraint', "Sir, बस 30 second में wrap up कर देती हूं। Important information है।")
        }
        
        audio_file, fallback_text = objection_mapping.get(intent, ('not_decided', "समझा जी।"))
        
        success = handler.play_response(
            'objections', audio_file,
            fallback_text=fallback_text
        )
        
        if success:
            handler.step = "interested_response" 
            return True
        return False
    
    def _handle_default_response(self, intent, handler):
        """🔧 FIXED: Handle default/unknown responses with information_request"""
        
        if intent == 'information_request':
            # General information request - provide purpose
            success = handler.play_response(
                'opening', 'general_purpose',
                fallback_text="जी, Unacademy से बोल रही हूं। आपके बच्चे के education के बारे में free guidance के लिए call किया था।"
            )
            return success
        
        elif intent == 'clarification_needed':
            success = handler.play_response(
                'utilities', 'clarification',
                fallback_text="क्या आप repeat कर सकते हैं? Clear नहीं सुना।"
            )
        else:
            success = handler.play_response(
                'utilities', 'understanding',
                fallback_text="समझा जी।"
            )
        
        return success
    
    # ================= EDUCATION STATE MANAGEMENT =================
    
    def _process_exam_interest(self, handler, intent):
        """Process exam interest and update education state"""
        
        if intent == 'jee_interested':
            handler.education_state['exam_interest'] = 'jee'
            self._update_lead_score(handler, 'jee_interest', 15)
        elif intent == 'neet_interested':
            handler.education_state['exam_interest'] = 'neet'
            self._update_lead_score(handler, 'neet_interest', 15)
        elif intent == 'both_confused':
            handler.education_state['exam_interest'] = 'both'
            self._update_lead_score(handler, 'exam_interest', 10)
        elif intent == 'positive':
            handler.education_state['exam_interest'] = 'general'
            self._update_lead_score(handler, 'general_interest', 5)
    
    def _process_qualification_intent(self, handler, intent):
        """Process qualification-related intents"""
        
        # Class information
        if intent in ['class_10th', 'class_11th', 'class_12th', 'drop_year']:
            class_mapping = {
                'class_10th': '10th',
                'class_11th': '11th', 
                'class_12th': '12th',
                'drop_year': 'drop'
            }
            handler.education_state['student_class'] = class_mapping[intent]
            
            # Score based on target demographics
            if intent in ['class_11th', 'class_12th']:
                self._update_lead_score(handler, 'target_class', 15)
            else:
                self._update_lead_score(handler, 'student_class', 10)
        
        # Preparation status
        elif intent in ['preparation_started', 'preparation_planning', 'not_started']:
            prep_mapping = {
                'preparation_started': 'started',
                'preparation_planning': 'planning',
                'not_started': 'not_started'
            }
            handler.education_state['preparation_status'] = prep_mapping[intent]
            
            if intent in ['preparation_started', 'preparation_planning']:
                self._update_lead_score(handler, 'preparation_status', 10)
    
    def _record_objection(self, handler, objection):
        """Record customer objection"""
        
        if objection not in handler.education_state['objections_raised']:
            handler.education_state['objections_raised'].append(objection)
            
            # Reduce lead score for objections
            objection_impact = {
                'fee_concern': -10,
                'already_coaching': -15,
                'too_early': -5,
                'family_decision': -5,
                'quality_doubt': -10,
                'time_constraint': -3
            }
            
            score_impact = objection_impact.get(objection, -5)
            self._update_lead_score(handler, f'objection_{objection}', score_impact)
    
    def _update_lead_score(self, handler, reason, points):
        """Update lead score with reason tracking"""
        
        old_score = handler.education_state['lead_score']
        handler.education_state['lead_score'] = max(0, min(100, old_score + points))
        
        print(f"🏆 Lead score updated: {old_score} → {handler.education_state['lead_score']} ({reason}: {points:+d})")
    
    def _calculate_final_lead_score(self, handler):
        """Calculate final lead score based on all factors"""
        
        final_adjustments = 0
        
        # Completeness bonus
        if (handler.education_state['student_class'] and 
            handler.education_state['exam_interest'] and 
            handler.education_state['preparation_status']):
            final_adjustments += 5
        
        # Engagement quality bonus
        if len(handler.education_state['objections_raised']) == 0:
            final_adjustments += 10
        
        # Conversation efficiency bonus
        if handler.attempts <= 6:
            final_adjustments += 5
        
        self._update_lead_score(handler, 'final_adjustments', final_adjustments)
        
        # Set interest level based on final score
        final_score = handler.education_state['lead_score']
        if final_score >= 70:
            handler.education_state['interest_level'] = 'high'
        elif final_score >= 50:
            handler.education_state['interest_level'] = 'medium'
        else:
            handler.education_state['interest_level'] = 'low'
        
        # Set decision maker
        if handler.education_state['parent_verified']:
            handler.education_state['decision_maker'] = 'parent'
        else:
            handler.education_state['decision_maker'] = 'unknown'
    
    def get_conversation_progress(self, handler):
        """📊 Get conversation progress metrics"""
        
        progress_steps = {
            'opening': 0.2,
            'introduction': 0.4,
            'qualification': 0.6,
            'interested_response': 0.8,
            'objection_handling': 0.7,
            'closing': 1.0
        }
        
        current_progress = progress_steps.get(handler.step, 0.0)
        
        # Adjust based on education state completion
        completion_bonus = 0.0
        
        if handler.education_state['parent_verified']:
            completion_bonus += 0.05
        if handler.education_state['student_class']:
            completion_bonus += 0.05
        if handler.education_state['exam_interest'] and handler.education_state['exam_interest'] != 'both':
            completion_bonus += 0.05
        if handler.education_state['preparation_status']:
            completion_bonus += 0.05
        if handler.education_state['guidance_requested']:
            completion_bonus += 0.1
        
        return min(current_progress + completion_bonus, 1.0)

# ================= TESTING =================

def test_fixed_education_flow():
    """🧪 Test fixed education flow with information_request"""
    
    print("🧪 Testing FIXED Education Flow")
    print("="*40)
    
    # Create mock handler
    class MockHandler:
        def __init__(self):
            self.step = "opening"
            self.attempts = 1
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
        
        def play_response(self, category, filename, fallback_text=""):
            print(f"🎵 Playing: {category}/{filename}")
            print(f"💬 Fallback: {fallback_text[:50]}...")
            return True
    
    # Test fixed education flow
    flow = EducationFlow()
    handler = MockHandler()
    
    # 🔧 TEST: Information request during opening
    print("✅ Testing information_request during opening...")
    result = flow._handle_parent_verification('information_request', handler)
    print(f"   Result: {result}")
    print(f"   Should play education_purpose audio")
    
    # 🔧 TEST: Parent confirmed
    print("\n✅ Testing parent confirmation...")
    result = flow._handle_parent_verification('parent_confirmed', handler)
    print(f"   Parent verified: {handler.education_state['parent_verified']}")
    print(f"   Lead score: {handler.education_state['lead_score']}")
    print(f"   Step: {handler.step}")
    
    # 🔧 TEST: Information request during introduction
    print("\n✅ Testing information_request during introduction...")
    result = flow._handle_educational_interest('information_request', handler)
    print(f"   Result: {result}")
    print(f"   Should play detailed_purpose audio")
    
    print("\n🎉 Fixed education flow test completed!")
    return True

if __name__ == "__main__":
    # Run fixed test
    test_fixed_education_flow()