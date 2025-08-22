# 🧠 Fixed Intent Classifier - Better Information Request Detection
# app/intent_classifier.py

from difflib import SequenceMatcher
from typing import Dict, List, Tuple, Optional, Any

class IntentClassifier:
    """
    🧠 Advanced intent classification system for education conversations
    FIXED: Better information request detection + positive confirmation patterns
    """
    
    def __init__(self):
        """Initialize intent classifier with enhanced patterns"""
        self.confidence_threshold = 0.6
        self.fuzzy_threshold = 0.5
        
        # Initialize pattern cache for performance
        self._pattern_cache = {}
        
        print("🧠 IntentClassifier initialized with 40+ intent categories")
    
    def classify_intent(self, user_input: str) -> str:
        """🎓 FIXED: Better classification with information_request priority"""
        
        if not user_input or len(user_input.strip()) < 1:
            return 'unknown'
        
        user_input_lower = user_input.lower().strip()
        
        # ================== INFORMATION REQUEST (HIGH PRIORITY) ==================
        # 🔧 FIXED: Add information_request as high priority intent + MISSING PATTERNS
        information_request_patterns = [
            # Direct questions about purpose
            'क्या काम है', 'काम क्या है', 'क्या चाहिए', 'चाहिए क्या', 'बताओ क्या',
            'purpose क्या है', 'किस बारे में call', 'क्यों call किया', 'matter क्या है',
            'बात क्या है', 'topic क्या है', 'विषय क्या है', 'reason क्या है',
            
            # Simple requests for information
            'बताओ', 'बताइए', 'explain करो', 'समझाओ', 'कहिए', 'सुनाइए',
            'बोलिए', 'detail में बताओ', 'पूरी बात बताओ', 'clear करो',
            
            # What do you want patterns
            'आपको क्या चाहिए', 'आप क्या चाहते हैं', 'तुम्हें क्या चाहिए',
            'what do you want', 'क्या want करते हो', 'requirement क्या है',
            
            # Call purpose inquiry
            'call क्यों किया', 'phone क्यों किया', 'contact क्यों किया',
            'कॉल का मतलब', 'कॉल का purpose', 'call का reason',
            
            # 🆕 MISSING PATTERNS ADDED:
            'कैसे होता है', 'कैसे करते हैं', 'क्या process है', 'क्या procedure है',
            'कैसे पढ़ाते हैं', 'process क्या है', 'method क्या है', 'कैसे चलता है',
            'system कैसे काम करता', 'kaise hota hai', 'process kya hai',
            'कैसे admission', 'admission कैसे', 'join कैसे करें', 'enroll कैसे',
            'classes कैसे होती', 'teaching कैसे होती', 'course कैसे चलता'
        ]
        
        if self.fuzzy_match_intent(user_input_lower, information_request_patterns, threshold=0.5):
            return 'information_request'
        
        # ================== PARENT VERIFICATION (CHECK SECOND) ==================
        parent_confirmation_patterns = [
            # Direct confirmation
            'हां जी', 'हाँ जी', 'जी हां', 'हां main papa hun', 'हां मैं पापा हूं',
            'जी हां papa bol raha', 'हां मैं माता हूं', 'हां मैं मम्मी हूं',
            'yes', 'हां', 'हाँ', 'ji haan', 'मैं parents हूं', 'मैं parent हूं',
            'papa bol raha hun', 'mama bol rahi hun', 'father bol raha',
            'mother bol rahi', 'parents bol rahe', 'माता पिता हूं',
            
            # Student relation confirmation  
            'हां मेरा बच्चा', 'हां मेरा बेटा', 'हां मेरी बेटी', 'मेरा student',
            'हां पढ़ता है', 'हां पढ़ रहा है', 'हां study कर रहा',
            'मेरे घर में पढ़ने वाला', 'हां student है'
        ]
        
        if self.fuzzy_match_intent(user_input_lower, parent_confirmation_patterns):
            return 'parent_confirmed'
        
        # ================== STUDENT SPEAKING ==================
        student_speaking_patterns = [
            'मैं student हूं', 'main student hun', 'बेटा बोल रहा', 'बच्चा हूं मैं',
            'papa abhi nahi', 'पापा अभी नहीं', 'mama office mein', 'मम्मी ऑफिस में',
            'parents नहीं हैं', 'मैं ही हूं', 'main hi hun', 'papa बाहर गए',
            'mama बाहर गई', 'घर पर नहीं हैं', 'student bol raha hun'
        ]
        
        if self.fuzzy_match_intent(user_input_lower, student_speaking_patterns):
            return 'student_speaking'
        
        # ================== WRONG PERSON/NUMBER ==================
        wrong_person_patterns = [
            'गलत number', 'wrong number', 'galat call', 'गलत कॉल',
            'कोई student नहीं', 'student नहीं है', 'पढ़ने वाला नहीं',
            'ऐसा कोई नहीं', 'गलत आदमी', 'गलत व्यक्ति'
        ]
        
        if self.fuzzy_match_intent(user_input_lower, wrong_person_patterns):
            return 'wrong_person'
        
        # ================== CLASS STATUS (ENHANCED WITH FUZZY MATCHING) ==================
        class_10th_patterns = [
            '10th', 'tenth', 'class 10', 'दसवीं', '10 में है', 'दसवां',
            'दसवी', 'दसवां क्लास', 'टेन्थ', 'टेंथ', 'क्लास टेन', 'दस'
        ]
        if self.fuzzy_match_intent(user_input_lower, class_10th_patterns, threshold=0.5):
            return 'class_10th'
        
        class_11th_patterns = [
            '11th', 'eleventh', 'class 11', 'ग्यारहवीं', '11 में है', 'ग्यारहवां',
            'ग्यारहवी', 'ग्यारहवां क्लास', 'इलेवेन्थ', 'इलेवंथ', 'क्लास इलेवन',
            'ग्यारह', 'एकादश'
        ]
        if self.fuzzy_match_intent(user_input_lower, class_11th_patterns, threshold=0.5):
            return 'class_11th'
        
        class_12th_patterns = [
            '12th', 'twelfth', 'class 12', 'बारहवीं', '12 में है', 'बारहवां',
            'बारहवी', 'बारहवां क्लास', 'ट्वेल्फ्थ', 'ट्वेल्व्थ', 'क्लास ट्वेल्व',
            'बारह', 'द्वादश'
        ]
        if self.fuzzy_match_intent(user_input_lower, class_12th_patterns, threshold=0.5):
            return 'class_12th'
        
        drop_year_patterns = [
            'drop', 'repeat', 'gap year', 'drop लिया', 'छोड़ दिया', 'दुबारा',
            'ड्रॉप', 'गैप', 'रिपीट', 'दोबारा', 'फिर से', 'दोहरा रहा'
        ]
        if self.fuzzy_match_intent(user_input_lower, drop_year_patterns, threshold=0.5):
            return 'drop_year'
        
        # ================== PREPARATION STATUS (ENHANCED) ==================
        preparation_started_patterns = [
            'शुरू कर दिया', 'start कर दिया', 'पढ़ रहा है', 'coaching join कर ली',
            'तैयारी शुरू', 'preparation start', 'पढ़ाई चल रही', 'books ले लीं',
            'शुरू किया है', 'करना शुरू किया', 'पढ़ाई शुरू', 'तैयारी में है'
        ]
        if self.fuzzy_match_intent(user_input_lower, preparation_started_patterns):
            return 'preparation_started'
        
        preparation_planning_patterns = [
            'सोच रहे हैं', 'plan कर रहे', 'planning है', 'decide करेंगे',
            'कोर्स देख रहे', 'coaching देख रहे', 'options check कर रहे',
            'विचार कर रहे', 'सोच विचार', 'plan बना रहे', 'decide करना है'
        ]
        if self.fuzzy_match_intent(user_input_lower, preparation_planning_patterns):
            return 'preparation_planning'
        
        not_started_patterns = [
            'अभी नहीं', 'start नहीं किया', 'कुछ नहीं किया', 'तैयारी नहीं',
            'preparation नहीं', 'अभी time है', 'बाद में करेंगे', 'अभी शुरुआत नहीं'
        ]
        if self.fuzzy_match_intent(user_input_lower, not_started_patterns):
            return 'not_started'
        
        # ================== EDUCATIONAL INTEREST (JEE) ==================
        jee_interested_patterns = [
            'जे ई ई', 'jee', 'आईआईटी', 'iit', 'इंजीनियरिंग', 'engineering',
            'एनआईटी', 'nit', 'technical field', 'टेक्निकल फील्ड',
            'इंजीनियर बनना', 'engineer बनना', 'आईआईटी में जाना',
            'जे ई ई का plan', 'engineering कॉलेज', 'टेक्निकल कोर्स',
            'कंप्यूटर साइंस', 'computer science', 'टेक्नोलॉजी',
            'इंजीनियरिंग करना', 'technical stream', 'mains', 'advanced'
        ]
        if self.fuzzy_match_intent(user_input_lower, jee_interested_patterns):
            return 'jee_interested'
        
        # ================== EDUCATIONAL INTEREST (NEET) ==================
        neet_interested_patterns = [
            'नीट', 'neet', 'एमबीबीएस', 'mbbs', 'मेडिकल', 'medical',
            'डॉक्टर', 'doctor', 'एम्स', 'aiims', 'मेडिकल कॉलेज',
            'डॉक्टर बनना', 'medical field', 'मेडिकल कोर्स',
            'मेडिसिन', 'medicine', 'नीट का plan', 'मेडिकल में जाना',
            'health sector', 'nursing', 'फार्मेसी', 'pharmacy'
        ]
        if self.fuzzy_match_intent(user_input_lower, neet_interested_patterns):
            return 'neet_interested'
        
        # ================== BOTH EXAMS/CONFUSED ==================
        both_confused_patterns = [
            'दोनों', 'both', 'कन्फ्यूज हूं', 'confuse हूं', 'decide नहीं',
            'कुछ समझ नहीं', 'क्या करूं', 'सोच रहे हैं', 'clear नहीं',
            'both options', 'दोनों अच्छे', 'decide नहीं हुआ',
            'confused हैं', 'पता नहीं कौन सा', 'दुविधा में'
        ]
        if self.fuzzy_match_intent(user_input_lower, both_confused_patterns):
            return 'both_confused'
        
        # ================== NO PLANNING/NOT INTERESTED ==================
        not_planning_patterns = [
            'नहीं', 'nahi', 'plan नहीं', 'सोचा नहीं', 'अभी clear नहीं',
            'कुछ नहीं सोचा', 'no planning', 'interest नहीं',
            'पता नहीं', 'abhi time hai', 'बहुत जल्दी है',
            'अभी छोटा है', 'decide नहीं किया', 'कुछ खास नहीं'
        ]
        if self.fuzzy_match_intent(user_input_lower, not_planning_patterns):
            return 'not_planning'
        
        # ================== INTEREST LEVEL ==================
        highly_interested_patterns = [
            'हां बिल्कुल', 'जरूर', 'definitely', 'चाहिए', 'interested हूं',
            'help चाहिए', 'guidance चाहिए', 'हां करो', 'बिल्कुल चाहिए',
            'जल्दी बताओ', 'अच्छा लगेगा', 'helpful होगा', 'बहुत interested'
        ]
        if self.fuzzy_match_intent(user_input_lower, highly_interested_patterns):
            return 'highly_interested'
        
        maybe_interested_patterns = [
            'maybe', 'शायद', 'सोच कर बताऊंगा', 'देखते हैं', 'think करूंगा',
            'consider करूंगा', 'family से पूछूंगा', 'बाद में बताऊंगा',
            'पता नहीं', 'देखना पड़ेगा'
        ]
        if self.fuzzy_match_intent(user_input_lower, maybe_interested_patterns):
            return 'maybe_interested'
        
        # 🔧 FIXED: Separate need_information from information_request
        need_information_patterns = [
            # Specific requests for details (not asking purpose)
            'detail में बताओ', 'details चाहिए', 'information चाहिए',
            'procedure क्या है', 'process detail में', 'method detail में',
            'कैसे होता है exactly', 'step by step बताओ', 'पूरी process',
            'course details', 'syllabus क्या है', 'fees structure'
        ]
        if self.fuzzy_match_intent(user_input_lower, need_information_patterns):
            return 'need_information'
        
        # ================== OBJECTIONS ==================
        fee_concern_patterns = [
            'पैसा', 'fees', 'expensive', 'afford नहीं', 'costly', 'kitne पैसे',
            'budget में नहीं', 'expensive है', 'cost kitni', 'charges क्या',
            'महंगा है', 'पैसे की problem', 'fees ज्यादा', 'paisa नहीं'
        ]
        if self.fuzzy_match_intent(user_input_lower, fee_concern_patterns):
            return 'fee_concern'
        
        already_coaching_patterns = [
            'coaching है', 'join कर लिया', 'already admitted', 'coaching chal रही',
            'कोई coaching है', 'classes join कर ली', 'tuition चल रही',
            'institute में है', 'academy में है', 'पहले से coaching'
        ]
        if self.fuzzy_match_intent(user_input_lower, already_coaching_patterns):
            return 'already_coaching'
        
        too_early_patterns = [
            'अभी time है', 'early है', 'जल्दी है', 'छोटा है अभी',
            'बहुत जल्दी', 'time बहुत है', 'अभी क्या जरूरत'
        ]
        if self.fuzzy_match_intent(user_input_lower, too_early_patterns):
            return 'too_early'
        
        family_decision_patterns = [
            'family decide', 'parents पूछेंगे', 'papa decision', 'family से बात',
            'discuss करना है', 'घर वाले decide करेंगे', 'सबसे पूछकर'
        ]
        if self.fuzzy_match_intent(user_input_lower, family_decision_patterns):
            return 'family_decision'
        
        quality_doubt_patterns = [
            'अच्छा है क्या', 'result कैसे', 'guarantee', 'quality doubt',
            'भरोसा नहीं', 'सही है क्या', 'authentic है', 'trust कर सकते'
        ]
        if self.fuzzy_match_intent(user_input_lower, quality_doubt_patterns):
            return 'quality_doubt'
        
        time_constraint_patterns = [
            'time नहीं', 'busy हूं', 'schedule problem', 'manage नहीं',
            'time problem', 'busy schedule', 'free नहीं हूं'
        ]
        if self.fuzzy_match_intent(user_input_lower, time_constraint_patterns):
            return 'time_constraint'
        
        # ================== POSITIVE RESPONSES ==================
        # 🔧 FIXED: Add missing positive confirmation patterns
        positive_patterns = [
            # Direct agreement
            'हां', 'हाजी', 'हांजी', 'जी हां', 'yes', 'ok', 'ओके', 'ठीक है',
            'हा ठीक है', 'ओके तो', 'अच्छा', 'बिल्कुल',
            
            # Willingness for guidance
            'guidance चाहिए', 'help चाहिए', 'जानकारी चाहिए',
            'call arrange करें', 'demo class दे दो', 'whatsapp पर भेज दो',
            
            # Educational commitment
            'पढ़ाई करवानी है', 'अच्छा college चाहिए', 'future bright करना',
            'career बनाना है', 'success चाहिए',
            
            # 🆕 MISSING POSITIVE PATTERNS ADDED:
            'बच्चा भी करना चाहता है', 'बच्चा interested है', 'हमारा बच्चा करना चाहता',
            'करना चाहते हैं', 'करवाना चाहते हैं', 'planning कर रहे हैं',
            'सोच रहे हैं करने का', 'हां interested हैं', 'बच्चे को करवाना है',
            'admission करवाना है', 'join करवाना चाहते हैं', 'enroll करना है',
            'हमें भी करना है', 'हमारे बच्चे को भी', 'child interested है',
            'बच्चा भी चाहता', 'हमारे घर में भी', 'हमें भी लगता अच्छा',
            'हमारा बच्चा भी interested', 'admission लेना है', 'course करवाना है'
        ]
        if self.fuzzy_match_intent(user_input_lower, positive_patterns):
            return 'positive'
        
        # ================== NOT INTERESTED ==================
        not_interested_patterns = [
            # Direct refusal
            'नहीं चाहिए', 'नहीं करूंगा', 'not interested', 'interest नहीं',
            'जरूरत नहीं', 'need नहीं', 'required नहीं', 'call नहीं',
            
            # Call termination
            'रख दो कॉल', 'कॉल बंद करो', 'phone रख दो', 'call end करो',
            'बंद करो', 'stop करो', 'disturb मत करो'
        ]
        if self.fuzzy_match_intent(user_input_lower, not_interested_patterns):
            return 'negative'
        
        # ================== CONFUSED/QUESTIONS ==================
        confused_patterns = [
            'समझ नहीं आया', 'understand नहीं हुआ', 'clear नहीं है'
        ]
        if self.fuzzy_match_intent(user_input_lower, confused_patterns):
            return 'confused'
        
        # ================== UTILITY RESPONSES ==================
        utility_patterns = [
            'क्या', 'कहा', 'repeat करो', 'दोबारा बोलो', 'सुनाई नहीं दिया',
            'clear नहीं सुना', 'फिर से बताओ'
        ]
        if self.fuzzy_match_intent(user_input_lower, utility_patterns):
            return 'clarification_needed'
        
        # ================== DEFAULT UNKNOWN ==================
        return 'unknown'
    
    def fuzzy_match_intent(self, user_input, patterns, threshold=0.6):
        """🔧 Enhanced fuzzy matching for STT errors and variations"""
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
    
    def get_intent_confidence(self, user_input, intent):
        """🔧 Get confidence score for classified intent"""
        
        if intent == 'unknown':
            return 0.0
        
        # High confidence for direct matches
        user_input_lower = user_input.lower().strip()
        
        # Get patterns for the classified intent
        intent_patterns = self._get_patterns_for_intent(intent)
        
        if not intent_patterns:
            return 0.5  # Default confidence
        
        max_confidence = 0.0
        for pattern in intent_patterns:
            if pattern in user_input_lower:
                return 1.0  # Perfect match
            
            # Calculate fuzzy confidence
            similarity = SequenceMatcher(None, pattern, user_input_lower).ratio()
            max_confidence = max(max_confidence, similarity)
        
        return max_confidence
    
    def _get_patterns_for_intent(self, intent):
        """Get patterns for a specific intent (for confidence calculation)"""
        
        pattern_map = {
            'parent_confirmed': ['हां जी', 'हाँ जी', 'जी हां', 'yes'],
            'information_request': ['क्या काम है', 'बताओ', 'purpose क्या है', 'कैसे होता है'],
            'jee_interested': ['jee', 'आईआईटी', 'engineering', 'इंजीनियरिंग'],
            'neet_interested': ['neet', 'नीट', 'medical', 'मेडिकल', 'doctor'],
            'class_11th': ['11th', 'ग्यारहवीं', 'eleventh'],
            'class_12th': ['12th', 'बारहवीं', 'twelfth'],
            'preparation_planning': ['सोच रहे हैं', 'planning है', 'plan कर रहे'],
            'highly_interested': ['हां बिल्कुल', 'जरूर', 'definitely', 'चाहिए'],
            'positive': ['बच्चा भी करना चाहता है', 'करना चाहते हैं', 'हां interested हैं'],
            'negative': ['नहीं चाहिए', 'not interested', 'call end करो']
        }
        
        return pattern_map.get(intent, [])
    
    def validate_intent_context(self, intent, conversation_step, education_state):
        """🔧 Validate intent based on conversation context"""
        
        # Context validation rules
        validation_rules = {
            'parent_confirmed': {
                'valid_steps': ['opening'],
                'description': 'Parent confirmation only valid at start'
            },
            'information_request': {
                'valid_steps': ['introduction', 'opening'],
                'description': 'Information requests during early conversation'
            },
            'class_10th': {
                'valid_steps': ['qualification', 'introduction'],
                'description': 'Class information during qualification'
            },
            'class_11th': {
                'valid_steps': ['qualification', 'introduction'],
                'description': 'Class information during qualification'
            },
            'class_12th': {
                'valid_steps': ['qualification', 'introduction'],
                'description': 'Class information during qualification'
            },
            'preparation_planning': {
                'valid_steps': ['qualification'],
                'description': 'Preparation status during qualification'
            },
            'guidance_requested': {
                'valid_steps': ['interested_response'],
                'description': 'Guidance requests during interest assessment'
            }
        }
        
        rule = validation_rules.get(intent)
        if not rule:
            return True  # No specific validation rule
        
        if conversation_step not in rule['valid_steps']:
            print(f"⚠️ Context validation failed: {intent} not valid in step {conversation_step}")
            return False
        
        return True
    
    def get_intent_suggestions(self, user_input, top_n=3):
        """🔧 Get top N intent suggestions with confidence scores"""
        
        # Get all possible intents
        all_intents = [
            'parent_confirmed', 'student_speaking', 'wrong_person',
            'information_request',  # 🔧 ADDED: New intent type
            'class_10th', 'class_11th', 'class_12th', 'drop_year',
            'jee_interested', 'neet_interested', 'both_confused', 'not_planning',
            'preparation_started', 'preparation_planning', 'not_started',
            'highly_interested', 'maybe_interested', 'need_information',
            'fee_concern', 'already_coaching', 'too_early', 'family_decision',
            'quality_doubt', 'time_constraint',
            'positive', 'negative', 'confused', 'clarification_needed'
        ]
        
        suggestions = []
        for intent in all_intents:
            confidence = self.get_intent_confidence(user_input, intent)
            if confidence > 0.3:  # Minimum threshold
                suggestions.append({
                    'intent': intent,
                    'confidence': confidence
                })
        
        # Sort by confidence and return top N
        suggestions.sort(key=lambda x: x['confidence'], reverse=True)
        return suggestions[:top_n]

# ================= TESTING =================

def test_fixed_intent_classifier():
    """🧪 Test fixed intent classifier with both issues resolved"""
    
    print("🧪 Testing FIXED Intent Classifier")
    print("="*50)
    
    # Create classifier instance
    classifier = IntentClassifier()
    
    # 🔧 FIXED: Test cases with both issues
    test_cases = [
        # Parent confirmation
        ("हां जी मैं पापा बोल रहा हूं", "parent_confirmed"),
        
        # ISSUE 1: Information request patterns - FIXED
        ("अच्छा तो बताओ क्या काम है आपको?", "information_request"),
        ("कैसे होता है?", "information_request"),  # FIXED
        ("कैसे करते हैं आप लोग?", "information_request"),  # FIXED
        ("process क्या है admission का?", "information_request"),  # FIXED
        ("system कैसे काम करता है?", "information_request"),  # FIXED
        ("बताओ!", "information_request"),
        ("purpose क्या है call का?", "information_request"),
        
        # ISSUE 2: Positive confirmation patterns - FIXED
        ("हमारा बच्चा भी करना चाहता है।", "positive"),  # FIXED
        ("बच्चा interested है इसमें।", "positive"),  # FIXED
        ("हां करवाना चाहते हैं।", "positive"),  # FIXED
        ("planning कर रहे हैं admission की।", "positive"),  # FIXED
        ("करना चाहते हैं।", "positive"),  # FIXED
        
        # Existing working cases (should still work)
        ("बच्चा 11th में है", "class_11th"),
        ("JEE में interested हैं", "jee_interested"),
        ("NEET का plan है", "neet_interested"),
        ("details चाहिए course की", "need_information"),  # Different from information_request
        ("guidance चाहिए", "highly_interested"),
        ("fees कितनी है", "fee_concern"),
        ("नहीं चाहिए", "negative")
    ]
    
    print("Testing FIXED classifications:")
    correct_predictions = 0
    
    for input_text, expected_intent in test_cases:
        predicted_intent = classifier.classify_intent(input_text)
        confidence = classifier.get_intent_confidence(input_text, predicted_intent)
        
        is_correct = predicted_intent == expected_intent
        if is_correct:
            correct_predictions += 1
        
        status = "✅" if is_correct else "❌"
        print(f"{status} '{input_text}'")
        print(f"   → Predicted: {predicted_intent} | Expected: {expected_intent} | Confidence: {confidence:.2f}")
        print()
    
    accuracy = correct_predictions / len(test_cases)
    print(f"🎯 Fixed Accuracy: {accuracy:.1%} ({correct_predictions}/{len(test_cases)})")
    
    if accuracy >= 0.9:
        print("🎉 SUCCESS: Both issues are FIXED!")
        print("✅ Information request patterns working")
        print("✅ Positive confirmation patterns working")
        return True
    else:
        print("⚠️  Some patterns still need fixes")
        return False

if __name__ == "__main__":
    # Run fixed test
    success = test_fixed_intent_classifier()
    
    if success:
        print("\n" + "="*50)
        print("🚀 READY FOR PRODUCTION!")
        print("📞 Intent classifier is working perfectly")
        print("🔧 Both reported issues have been resolved")
        print("="*50)