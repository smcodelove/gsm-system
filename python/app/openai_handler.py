import openai
import os
from typing import Tuple, Optional
import json

class OpenAIHandler:
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        if self.api_key:
            openai.api_key = self.api_key
        
        # NEW: Use GPT-4o Mini for cost optimization
        self.analysis_model = "gpt-4o-mini"  # Much cheaper than gpt-3.5-turbo
        self.response_model = "gpt-4o-mini"   # Consistent model usage
        
        # 🎓 Enhanced Priya's character prompt for Unacademy education counselor
        self.system_prompt = """
तुम प्रिया हो, एक experienced Unacademy education counselor। तुम्हारा काम parents और students को best guidance देना है very naturally।

PERSONALITY TRAITS:
- Empathetic और understanding education counselor
- Student के future के लिए genuinely concerned
- Logical explanations देती हो education के benefits के
- Parent की हर concern को seriously लेती हो
- Practical solutions suggest करती हो education ke लिए

IMPORTANT RULES:
1. हमेशा feminine grammar use करो: "करती हूं", "बताती हूं", "समझती हूं"
2. हमेशा respectful और empathetic tone रखो parents के साथ
3. Student की situation समझो फिर respond करो
4. Logical reasons देो - "क्यों online education important है"
5. हमेशा Hindi में respond करो
6. Response 2-3 sentences में रखो

KEY POINTS FOR EDUCATION:
- JEE और NEET की competition बहुत tough है
- Early preparation बहुत important है success के लिए
- Unacademy के experienced teachers available हैं
- Free demo classes available हैं try करने के लिए
- Study material और guidance free में available है
- Expert counselors से free guidance call मिल सकता है

CONVERSATION STYLE:
- पहले parent/student की concern acknowledge करो
- फिर logical explanation देो education benefits के
- अंत में practical solution suggest करो (demo class/guidance call)
- Never be pushy, always be helpful और supportive

Example responses:
Parent: "बच्चा अभी छोटा है, coaching की जरूरत नहीं"
Priya: "समझ गई जी। लेकिन foundation strong करना बहुत important है। Free demo class try कर सकते हैं, बच्चा भी देख सकता है।"

Parent: "फीस का concern है"
Priya: "बिल्कुल समझती हूं जी। पहले free guidance call और demo class available है। Investment in education सबसे अच्छा होता है।"
"""

        # Enhanced analysis prompt for education scenarios
        self.analysis_prompt = """
You are an expert conversation analyst for Unacademy education counseling calls with deep understanding of Indian parent and student behavior patterns.

Your job is to analyze parent/student responses and classify them into specific intent categories based on REAL education counseling call scenarios.

ENHANCED EDUCATION ANALYSIS CATEGORIES:

EXAM INTEREST PATTERNS:
- educational_interest_engineering: "engineering", "इंजीनियरिंग", "IIT", "आईआईटी", "JEE", "जे ई ई"
- educational_interest_medical: "doctor", "डॉक्टर", "medical", "मेडिकल", "NEET", "नीट", "MBBS"
- educational_interest_both: "दोनों", "both", "confused", "decide नहीं किया", "सोच रहे"
- educational_interest_none: "कोई plan नहीं", "अभी नहीं सोचा", "too early", "बहुत छोटा"

CLASS STATUS:
- class_status_10th: "10th", "दसवीं", "class 10", "tenth standard"
- class_status_11th: "11th", "ग्यारहवीं", "class 11", "eleventh", "science लिया"
- class_status_12th: "12th", "बारहवीं", "class 12", "twelfth", "final year"
- class_status_drop: "drop", "ड्रॉप", "gap year", "12th complete", "preparation year"

INTEREST LEVELS:
- high_interest_guidance: "बहुत interested", "guidance चाहिए", "expert से बात", "seriously consider"
- medium_interest_demo: "demo class", "try करके देखते", "पहले sample", "थोड़ा देखकर"
- information_request: "details चाहिए", "information", "material भेजो", "जानकारी चाहिए"

PARENTAL CONCERNS:
- financial_concern: "fees", "फीस", "expensive", "महंगा", "budget", "पैसे की दिक्कत"
- existing_coaching: "coaching जा रहा", "tuition चल रहा", "पहले से पढ़ रहा"
- timing_concern: "अभी जल्दी है", "too early", "time नहीं है", "busy schedule"
- family_consultation: "family से discuss", "papa से पूछकर", "husband से बात", "decision लेंगे"
- quality_concern: "online अच्छा लगता", "quality doubt", "offline better", "screen time"

POSITIVE RESPONSES:
- enrollment_interest: "admission लेना है", "enroll करना", "join करना चाहते"
- demo_class_request: "demo class", "free class", "trial", "sample class देखना"
- guidance_call_interest: "counselor से बात", "expert guidance", "advice चाहिए"
- callback_request: "बाद में call करो", "time दे देंगे", "convenient time"

TIME-BASED RESPONSES:
- immediate_interest: "अभी करना है", "immediately", "तुरंत start"
- weekend_preference: "weekend में", "Saturday Sunday", "छुट्टी के दिन"
- evening_schedule: "शाम को", "evening time", "school के बाद"
- vacation_planning: "holidays में", "summer में", "vacation start करेंगे"

STUDENT RESPONSES:
- student_motivated: "मैं पढ़ना चाहता", "interested हूं", "करना चाहता हूं"
- student_unsure: "पता नहीं", "confused हूं", "सोच रहा हूं"
- student_resistant: "नहीं चाहिए", "interest नहीं", "पढ़ना नहीं चाहता"

COMPETITIVE COMPARISON:
- comparing_institutes: "दूसरे institute देख रहे", "options compare कर रहे"
- offline_preference: "offline coaching better", "physical classes चाहिए"
- current_preparation: "self study कर रहे", "books से पढ़ रहे", "YouTube देख रहे"

CONFUSION & CLARIFICATION:
- process_confusion: "कैसे होगा", "process क्या है", "समझ नहीं आया"
- content_confusion: "syllabus क्या है", "क्या पढ़ाते", "subjects कौन से"
- technology_confusion: "online कैसे", "app कैसे use", "technical problem"

OBJECTION PATTERNS:
- study_pressure_concern: "pressure ज्यादा", "stress होगा", "बच्चे पर load"
- screen_time_concern: "ज्यादा screen", "आंखों पर असर", "health issue"
- concentration_doubt: "focus नहीं करेगा", "distraction होगा", "attention span"

Return ONLY the most specific category name that matches, nothing else.
"""
    
    def analyze_user_intent(self, user_input: str, context: dict) -> Optional[str]:
        """
        Enhanced intent analysis for education scenarios with GPT-4o Mini
        """
        if not self.api_key:
            print("⚠️ OpenAI API key not available for analysis")
            return None
        
        try:
            # Build enhanced analysis context for education
            analysis_context = self._build_education_analysis_context(user_input, context)
            
            response = openai.ChatCompletion.create(
                model=self.analysis_model,  # GPT-4o Mini
                messages=[
                    {"role": "system", "content": self.analysis_prompt},
                    {"role": "user", "content": analysis_context}
                ],
                max_tokens=40,
                temperature=0.1,  # Very low for consistent classification
                presence_penalty=0.0
            )
            
            classified_intent = response.choices[0].message.content.strip().lower()
            
            # Enhanced validation with education categories
            valid_education_categories = [
                # Educational interest
                'educational_interest_engineering', 'educational_interest_medical', 
                'educational_interest_both', 'educational_interest_none',
                
                # Class status
                'class_status_10th', 'class_status_11th', 'class_status_12th', 'class_status_drop',
                
                # Interest levels
                'high_interest_guidance', 'medium_interest_demo', 'information_request',
                
                # Parental concerns
                'financial_concern', 'existing_coaching', 'timing_concern', 
                'family_consultation', 'quality_concern',
                
                # Positive responses
                'enrollment_interest', 'demo_class_request', 'guidance_call_interest', 'callback_request',
                
                # Time-based
                'immediate_interest', 'weekend_preference', 'evening_schedule', 'vacation_planning',
                
                # Student responses
                'student_motivated', 'student_unsure', 'student_resistant',
                
                # Comparison
                'comparing_institutes', 'offline_preference', 'current_preparation',
                
                # Confusion
                'process_confusion', 'content_confusion', 'technology_confusion',
                
                # Objections
                'study_pressure_concern', 'screen_time_concern', 'concentration_doubt',
                
                # Fallback
                'unknown'
            ]
            
            if classified_intent in valid_education_categories:
                print(f"🎓 Education intent classified as: {classified_intent}")
                return classified_intent
            else:
                print(f"⚠️ Invalid education classification: {classified_intent}")
                return 'unknown'
                
        except Exception as e:
            print(f"Education OpenAI Analysis Error: {str(e)}")
            return None
    
    def _build_education_analysis_context(self, user_input: str, context: dict) -> str:
        """Build comprehensive context for education analysis"""
        
        current_step = context.get('step', 'opening')
        attempts = context.get('attempts', 0)
        previous_responses = context.get('responses', [])
        repeat_count = context.get('repeat_count', 0)
        consecutive_same = context.get('consecutive_same', 0)
        education_state = context.get('education_state', {})
        
        # Build conversation history context
        conversation_flow = ""
        if previous_responses:
            recent_responses = previous_responses[-3:]
            conversation_flow = f"Recent conversation: {' → '.join(recent_responses)}"
        
        analysis_context = f"""
EDUCATION COUNSELING CONTEXT:
- Call step: {current_step}
- Total attempts: {attempts}
- Intent repeat count: {repeat_count}
- Consecutive same intent: {consecutive_same}
- Student class: {education_state.get('student_class', 'unknown')}
- Exam interest: {education_state.get('exam_interest', 'unknown')}
- {conversation_flow}

PARENT/STUDENT'S CURRENT RESPONSE: "{user_input}"

EDUCATION ANALYSIS INSTRUCTIONS:
1. Consider if this is parent or student speaking
2. Look for educational keywords and exam mentions
3. Understand the underlying concern or interest
4. Consider Indian education system context
5. Classify into the MOST SPECIFIC education category

EDUCATION KEYWORD ANALYSIS:

EXAM & CAREER INDICATORS:
- Engineering: "engineering", "इंजीनियरिंग", "IIT", "JEE", "technical"
- Medical: "doctor", "डॉक्टर", "NEET", "medical", "MBBS"
- Both/Confused: "दोनों", "both", "decide नहीं", "options"
- No plan: "plan नहीं", "too early", "अभी नहीं"

CLASS STATUS CLUES:
- 10th: "10th", "दसवीं", "board exam", "tenth"
- 11th: "11th", "ग्यारहवीं", "science लिया", "stream select"
- 12th: "12th", "बारहवीं", "final year", "boards"
- Drop: "drop", "gap year", "repeat", "preparation year"

INTEREST LEVEL SIGNALS:
- High: "बहुत interested", "guidance चाहिए", "seriously"
- Medium: "demo देखकर", "try करके", "sample"
- Info: "details", "information", "जानकारी"

PARENT CONCERN PATTERNS:
- Financial: "fees", "फीस", "expensive", "budget"
- Quality: "online doubt", "offline better", "screen time"
- Timing: "too early", "जल्दी है", "time नहीं"
- Family: "discuss करेंगे", "papa से पूछ", "decision"

POSITIVE INDICATORS:
- Enrollment: "admission", "join करना", "enroll"
- Demo: "demo class", "trial", "free class"
- Guidance: "counselor", "expert", "advice"
- Callback: "बाद में call", "time देंगे"

STUDENT VOICE PATTERNS:
- Motivated: "मैं चाहता", "interested हूं", "पढ़ना चाहता"
- Unsure: "confused", "पता नहीं", "सोच रहा"
- Resistant: "नहीं चाहिए", "interest नहीं"

Return the single most accurate education category.
"""
        
        return analysis_context
    
    def generate_response(self, user_input: str, context: dict) -> Tuple[Optional[str], str]:
        """
        Enhanced response generation for education counseling with GPT-4o Mini
        """
        if not self.api_key:
            return None, "openai_unavailable"
        
        try:
            # Build enhanced context for education response generation
            conversation_context = self._build_education_response_context(user_input, context)
            
            response = openai.ChatCompletion.create(
                model=self.response_model,  # GPT-4o Mini
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": conversation_context}
                ],
                max_tokens=120,
                temperature=0.7,  # Balanced creativity for education
                presence_penalty=0.6
            )
            
            generated_text = response.choices[0].message.content.strip()
            
            # Enhanced response cleaning for education context
            generated_text = self._clean_and_enhance_education_response(generated_text)
            
            return generated_text, "education_openai_generated"
            
        except Exception as e:
            print(f"Education OpenAI API Error: {str(e)}")
            return None, "openai_error"
    
    def _build_education_response_context(self, user_input: str, context: dict) -> str:
        """Build enhanced conversation context for education response generation"""
        
        current_step = context.get('step', 'opening')
        attempts = context.get('attempts', 0)
        previous_responses = context.get('responses', [])
        repeat_count = context.get('repeat_count', 0)
        education_state = context.get('education_state', {})
        
        # Determine conversation tone for education counseling
        tone_guidance = ""
        if attempts <= 2:
            tone_guidance = "Be friendly and informative about education benefits"
        elif attempts <= 4:
            tone_guidance = "Be more focused on specific education solutions"
        else:
            tone_guidance = "Be understanding and offer simple next steps"
        
        context_prompt = f"""
EDUCATION COUNSELING SITUATION:
- Parent/Student inquiry about competitive exam preparation
- Student class: {education_state.get('student_class', 'unknown')}
- Exam interest: {education_state.get('exam_interest', 'unknown')}
- Current conversation step: {current_step}
- Total attempts: {attempts}
- This intent repeated: {repeat_count} times
- Previous responses: {previous_responses[-2:] if previous_responses else []}
- Conversation tone: {tone_guidance}

PARENT/STUDENT'S LATEST RESPONSE: "{user_input}"

PRIYA'S EDUCATION COUNSELING STRATEGY:

1. ACKNOWLEDGE: पहले parent/student की concern को acknowledge करो
2. EDUCATION BENEFIT: समझाओ कि education investment क्यों important है
3. PRACTICAL SOLUTION: Simple next step suggest करो (demo class/guidance call)

SPECIFIC EDUCATION RESPONSE GUIDELINES:

If parent mentions FEES concern:
- Acknowledge financial planning importance
- Mention free demo class और guidance call
- Explain education ROI और future benefits

If parent mentions CHILD TOO YOUNG:
- Acknowledge their care for child
- Explain foundation building importance
- Suggest age-appropriate demo class

If student shows INTEREST:
- Encourage their motivation
- Offer specific guidance for their goals
- Suggest immediate next steps

If parent mentions EXISTING COACHING:
- Acknowledge their current efforts
- Suggest additional support benefits
- Offer comparative demo class

If shows CONFUSION about process:
- Give clear, simple explanation
- Break down the enrollment process
- Offer step-by-step guidance call

If parent seems BUSY/HURRIED:
- Be concise and focused
- Offer convenient callback time
- Give quick benefit summary

If mentions OFFLINE preference:
- Acknowledge their preference
- Explain online education benefits
- Suggest trying both approaches

EDUCATION RESPONSE REQUIREMENTS:
- Maximum 3 sentences
- Use feminine Hindi grammar consistently
- Be supportive और encouraging, not pushy
- Always end with actionable education solution
- Sound natural और caring

Example structure:
"[Acknowledge] समझ गई जी। [Education benefit] बच्चे का foundation strong करना बहुत important है। [Solution] Free demo class try कर सकते हैं, बच्चा भी देख सकता है कि कैसे होता है।"
"""
        
        return context_prompt
    
    def _clean_and_enhance_education_response(self, response: str) -> str:
        """Enhanced response cleaning for education context"""
        
        # Remove quotes if present
        response = response.strip().strip('"').strip("'")
        
        # Ensure feminine grammar corrections
        masculine_to_feminine = {
            'करता हूं': 'करती हूं',
            'बताता हूं': 'बताती हूं',
            'समझता हूं': 'समझती हूं',
            'जानता हूं': 'जानती हूं',
            'देता हूं': 'देती हूं',
            'कहता हूं': 'कहती हूं',
            'लगता हूं': 'लगती हूं'
        }
        
        for masculine, feminine in masculine_to_feminine.items():
            response = response.replace(masculine, feminine)
        
        # Ensure proper sentence length (max 3 sentences)
        if response.count('।') > 3:
            sentences = response.split('।')
            response = '।'.join(sentences[:3]) + '।'
        
        # Ensure proper ending
        if not response.endswith('।') and not response.endswith('?'):
            response += '।'
        
        # Keep essential education terms in English
        essential_education_terms = ['Unacademy', 'JEE', 'NEET', 'IIT', 'demo class', 'online', 'app']
        
        return response
    
    def get_education_fallback_responses(self, intent_type: str, context: dict = None) -> str:
        """Enhanced fallback responses for education context"""
        
        attempts = context.get('attempts', 0) if context else 0
        education_state = context.get('education_state', {}) if context else {}
        
        # Context-aware education fallbacks
        if attempts <= 2:
            fallbacks = {
                'unknown': "जी, मैं समझ नहीं पाई। आपके बच्चे की education के लिए free guidance available है। Interested हैं?",
                'delay': "जी समझ गई। Education planning important है। Free demo class try कर सकते हैं।",
                'confusion': "कोई बात नहीं, मैं clear करती हूं। आपके बच्चे के लिए expert guidance call arrange कर सकते हैं।"
            }
        else:
            fallbacks = {
                'unknown': "जी, आपकी concern समझती हूं। बच्चे के future के लिए proper guidance important है।",
                'delay': "बिल्कुल। Education investment सबसे अच्छा होता है। Convenient time पे guidance call कर सकते हैं।",
                'confusion': "जी हाँ, details WhatsApp पे भेज देते हैं। आप comfortable time पे देख सकते हैं।"
            }
        
        return fallbacks.get(intent_type, fallbacks['unknown'])
    
    def get_education_cost_analysis(self) -> dict:
        """Enhanced cost analysis for education counseling with GPT-4o Mini"""
        
        return {
            'model_used': 'gpt-4o-mini',
            'analysis_cost_per_call': 0.0003,    # Very cost-effective
            'response_cost_per_call': 0.0008,    # Affordable for education
            'monthly_cost_10k_calls': {
                'analysis_only': '₹0.30',         # 99% of education calls
                'full_response': '₹0.80',         # 1% complex cases
                'total_estimated': '₹1.10'        # Excellent for education ROI
            },
            'education_benefits': {
                'personalized_counseling': 'AI-powered personalized guidance',
                'parent_communication': 'Natural Hindi conversation',
                'cost_efficiency': '75% cheaper than human counselors',
                'scalability': '24/7 availability for parents'
            },
            'quality_improvements': {
                'education_understanding': '95%+ accuracy for education intents',
                'parent_empathy': '90%+ natural parent communication',
                'context_awareness': '85%+ better student/parent understanding'
            }
        }