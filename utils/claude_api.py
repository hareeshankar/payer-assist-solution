import anthropic
import streamlit as st
import json
from typing import Dict, List, Optional

class ClaudeAPI:
    """Integration with Claude API for intelligent content generation"""

    def __init__(self):
        """Initialize Claude API client"""
        try:
            # Try to get API key from Streamlit secrets
            self.api_key = st.secrets.get("ANTHROPIC_API_KEY", None)
        except:
            self.api_key = None

        self.client = None
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)

    def is_configured(self) -> bool:
        """Check if Claude API is configured"""
        return self.client is not None

    def generate_appeal_letter(
        self,
        auth_data: Dict,
        policy_data: Dict,
        member_data: Optional[Dict] = None
    ) -> str:
        """Generate a comprehensive appeal letter using Claude"""

        if not self.is_configured():
            return self._fallback_appeal_letter(auth_data, policy_data)

        prompt = f"""You are a medical billing specialist writing a professional appeal letter for a denied prior authorization.

Authorization Details:
- PA Number: {auth_data.get('pa_number', 'N/A')}
- Member: {auth_data.get('member_id', 'N/A')}
- Service: {auth_data['service']} (CPT {auth_data['cpt_code']})
- Diagnosis: {auth_data['diagnosis']}
- Provider: {auth_data['requesting_provider']}
- Denial Reason: {auth_data.get('denial_reason', 'N/A')}
- Required Criteria: {auth_data.get('required_criteria', 'N/A')}

Clinical Policy Requirements:
- Policy: {policy_data['policy_name']}
- Criteria:
{chr(10).join([f"  - {c}" for c in policy_data['criteria']])}

Write a professional, persuasive appeal letter that:
1. Addresses the specific denial reason
2. Provides clinical justification based on the policy criteria
3. Includes medical necessity arguments
4. Requests reconsideration with supporting rationale
5. Maintains a professional, respectful tone
6. Follows standard medical appeal letter format

The letter should be detailed, evidence-based, and compelling."""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.7,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )

            return message.content[0].text

        except Exception as e:
            st.warning(f"Claude API error: {str(e)}. Using fallback template.")
            return self._fallback_appeal_letter(auth_data, policy_data)

    def generate_claim_appeal(
        self,
        claim_data: Dict,
        denial_analysis: Dict,
        member_data: Optional[Dict] = None
    ) -> str:
        """Generate a claim appeal letter using Claude"""

        if not self.is_configured():
            return self._fallback_claim_appeal(claim_data, denial_analysis)

        prompt = f"""You are a medical billing specialist writing a professional appeal for a denied insurance claim.

Claim Details:
- Claim ID: {claim_data['claim_id']}
- Member: {claim_data['member_id']}
- Provider: {claim_data['provider']}
- Service Date: {claim_data['service_date']}
- Service Type: {claim_data['service_type']}
- CPT Codes: {', '.join(claim_data['cpt_codes'])}
- Diagnosis Codes: {', '.join(claim_data['diagnosis_codes'])}
- Billed Amount: ${claim_data['billed_amount']:.2f}

Denial Information:
- Denial Code: {claim_data['denial_code']}
- Denial Reason: {claim_data['denial_reason']}
- Detail: {claim_data['denial_detail']}
- Category: {denial_analysis['category']}

Common Causes:
{chr(10).join([f"- {c}" for c in denial_analysis['common_causes']])}

Resolution Steps:
{chr(10).join([f"{i+1}. {s}" for i, s in enumerate(denial_analysis['resolution_steps'])])}

Write a professional, compelling claim appeal letter that:
1. Clearly states the claim being appealed
2. Addresses the specific denial reason
3. Provides evidence why the claim should be paid
4. References relevant policy provisions
5. Requests specific action (reconsideration and payment)
6. Maintains professional tone
7. Follows standard claim appeal format

The letter should be persuasive and well-documented."""

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.7,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )

            return message.content[0].text

        except Exception as e:
            st.warning(f"Claude API error: {str(e)}. Using fallback template.")
            return self._fallback_claim_appeal(claim_data, denial_analysis)

    def chat_response(
        self,
        user_message: str,
        context_data: Optional[Dict] = None,
        chat_history: Optional[List] = None
    ) -> str:
        """Generate a chat response based on available data"""

        if not self.is_configured():
            return "I'm currently in demo mode. Please configure the Claude API key to enable the AI chat assistant."

        # Build context from available data
        context = self._build_context(context_data)

        system_prompt = f"""You are a helpful healthcare payer assistant that helps users understand:
- Member eligibility and benefits
- Prior authorization status and requirements
- Claim denials and resolution steps
- Healthcare billing and insurance processes

Available Context:
{context}

Provide clear, accurate, and helpful responses. If you don't have specific information, guide the user on what to check or where to find it.
Keep responses concise but informative."""

        messages = []

        # Add chat history if provided
        if chat_history:
            messages.extend(chat_history)

        # Add current user message
        messages.append({
            "role": "user",
            "content": user_message
        })

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1000,
                temperature=0.7,
                system=system_prompt,
                messages=messages
            )

            return message.content[0].text

        except Exception as e:
            return f"I encountered an error: {str(e)}. Please try again."

    def _build_context(self, context_data: Optional[Dict]) -> str:
        """Build context string from available data"""
        if not context_data:
            return "No specific context available."

        context_parts = []

        if "member" in context_data:
            member = context_data["member"]
            context_parts.append(f"Member: {member.get('name', 'N/A')} ({member.get('plan', 'N/A')} plan)")

        if "prior_auth" in context_data:
            pa = context_data["prior_auth"]
            context_parts.append(f"Prior Auth: {pa.get('service', 'N/A')} - Status: {pa.get('status', 'N/A')}")

        if "claim" in context_data:
            claim = context_data["claim"]
            context_parts.append(f"Claim: {claim.get('service_type', 'N/A')} - Status: {claim.get('status', 'N/A')}")

        return "\n".join(context_parts) if context_parts else "General inquiry"

    def _fallback_appeal_letter(self, auth_data: Dict, policy_data: Dict) -> str:
        """Fallback template when Claude API is not available"""
        from datetime import datetime

        return f"""APPEAL REQUEST FOR PRIOR AUTHORIZATION DENIAL

Reference Number: {auth_data.get('pa_number', 'N/A')}
Date: {datetime.now().strftime('%B %d, %Y')}

Dear Medical Review Team,

I am writing to appeal the denial of prior authorization for {auth_data['service']} (CPT {auth_data['cpt_code']}) for member {auth_data['member_id']}.

DENIAL REASON:
{auth_data.get('denial_reason', 'N/A')}

BASIS FOR APPEAL:
The treating physician, {auth_data['requesting_provider']}, has documented medical necessity for this service based on the member's diagnosis of {auth_data['diagnosis']}.

CLINICAL JUSTIFICATION:
According to your clinical policy "{policy_data['policy_name']}", the following criteria apply:
{chr(10).join([f"• {criterion}" for criterion in policy_data['criteria']])}

We respectfully request that you reconsider this determination based on:
1. Clinical documentation supporting medical necessity
2. The member's specific clinical presentation and failed conservative measures
3. Evidence-based treatment guidelines for this condition

REQUESTED ACTION:
Please approve the requested {auth_data['service']} to allow the member to receive medically necessary care.

If you require additional clinical documentation, please contact {auth_data['requesting_provider']} directly.

Thank you for your prompt attention to this appeal.

Sincerely,
[Provider/Member Representative Name]

---
Note: This is a template. For AI-enhanced letters, configure Claude API key."""

    def _fallback_claim_appeal(self, claim_data: Dict, denial_analysis: Dict) -> str:
        """Fallback template for claim appeals"""
        from datetime import datetime

        return f"""CLAIM APPEAL REQUEST

Claim ID: {claim_data['claim_id']}
Date: {datetime.now().strftime('%B %d, %Y')}
Member: {claim_data['member_id']}
Provider: {claim_data['provider']}
Service Date: {claim_data['service_date']}

Dear Claims Review Department,

I am writing to formally appeal the denial of claim {claim_data['claim_id']} for services rendered on {claim_data['service_date']}.

CLAIM DETAILS:
Service Type: {claim_data['service_type']}
CPT Codes: {', '.join(claim_data['cpt_codes'])}
Diagnosis Codes: {', '.join(claim_data['diagnosis_codes'])}
Billed Amount: ${claim_data['billed_amount']:.2f}

DENIAL INFORMATION:
Denial Code: {claim_data['denial_code']}
Denial Reason: {claim_data['denial_reason']}
Detail: {claim_data['denial_detail']}

DENIAL CATEGORY:
{denial_analysis['category']}

BASIS FOR APPEAL:
{chr(10).join([f"{i+1}. {step}" for i, step in enumerate(denial_analysis['resolution_steps'])])}

REQUESTED ACTION:
We respectfully request that you reconsider this claim and process payment for the medically necessary services rendered.

Thank you for your prompt attention to this matter.

Sincerely,
[Provider/Billing Representative Name]

---
Note: This is a template. For AI-enhanced letters, configure Claude API key."""
