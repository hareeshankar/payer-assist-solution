import streamlit as st
import time
from datetime import datetime
from utils.data_loader import DataLoader

class ClaimDenialAgent:
    """Agent for analyzing and resolving claim denials"""

    def __init__(self):
        self.data_loader = DataLoader()
        self.claims = self.data_loader.load_claims()
        self.members = self.data_loader.load_members()

    def simulate_step(self, message, duration=0.8):
        """Simulate agent thinking with a progress message"""
        with st.status(message, expanded=True) as status:
            time.sleep(duration)
            status.update(label=f"✓ {message}", state="complete")

    def fetch_claim(self, claim_id):
        """Fetch claim details"""
        self.simulate_step(f"Fetching claim details for {claim_id}...")
        return self.claims.get(claim_id)

    def analyze_denial_code(self, denial_code):
        """Analyze denial code and provide resolution steps"""
        self.simulate_step(f"Analyzing denial code {denial_code}...")

        denial_resolutions = {
            "CO-50": {
                "category": "Non-Covered Service",
                "common_causes": [
                    "Service not included in benefit plan",
                    "Incorrect modifier usage",
                    "Service bundled with another procedure"
                ],
                "resolution_steps": [
                    "Review member's benefit plan for coverage",
                    "Verify correct CPT code and modifiers",
                    "Check for bundling edits (CCI edits)",
                    "Consider appealing with medical necessity documentation"
                ]
            },
            "CO-97": {
                "category": "Duplicate/Overlapping Services",
                "common_causes": [
                    "Duplicate claim submission",
                    "Same service billed twice",
                    "Overlapping service dates"
                ],
                "resolution_steps": [
                    "Verify original claim was not processed",
                    "Check for duplicate submissions",
                    "Request claim reconsideration if not duplicate",
                    "Provide proof of separate services if applicable"
                ]
            },
            "CO-16": {
                "category": "Missing Information/Documentation",
                "common_causes": [
                    "Prior authorization not obtained",
                    "Missing clinical documentation",
                    "Incomplete claim information"
                ],
                "resolution_steps": [
                    "Obtain required prior authorization retroactively if allowed",
                    "Submit missing documentation",
                    "File corrected claim with complete information",
                    "Appeal with necessary supporting documents"
                ]
            }
        }

        return denial_resolutions.get(denial_code, {
            "category": "Other Denial",
            "common_causes": ["Review claim details"],
            "resolution_steps": ["Contact payer for clarification"]
        })

    def generate_appeal_letter(self, claim_data, denial_analysis):
        """Generate claim appeal letter"""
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
We respectfully request that you reconsider this claim and process payment for the medically necessary services rendered. The services were performed in accordance with accepted medical standards and met all coverage criteria under the member's benefit plan.

Supporting documentation is attached for your review.

Please process this appeal within the required timeframe and notify us of your determination.

Thank you for your prompt attention to this matter.

Sincerely,
[Provider/Billing Representative Name]
"""

    def generate_corrected_claim_summary(self, claim_data, corrections):
        """Generate summary of corrections needed for resubmission"""
        return f"""CORRECTED CLAIM RESUBMISSION SUMMARY

Original Claim ID: {claim_data['claim_id']}
Resubmission Date: {datetime.now().strftime('%B %d, %Y')}

ORIGINAL CLAIM INFORMATION:
Service Date: {claim_data['service_date']}
Provider: {claim_data['provider']}
Billed Amount: ${claim_data['billed_amount']:.2f}

CORRECTIONS APPLIED:
{chr(10).join([f"• {correction}" for correction in corrections])}

RESUBMISSION CHECKLIST:
☐ All required documentation attached
☐ Prior authorization obtained (if required)
☐ Correct CPT and diagnosis codes verified
☐ Modifiers reviewed and corrected
☐ Service date and provider information accurate
☐ Appeal letter included

Please resubmit this claim with the above corrections.
"""

    def suggest_next_steps(self, claim_data, denial_analysis):
        """Suggest next steps based on denial analysis"""
        steps = []

        if claim_data.get('can_appeal'):
            days_until_deadline = (datetime.strptime(claim_data['appeal_deadline'], '%Y-%m-%d') - datetime.now()).days
            steps.append({
                "action": "File Appeal",
                "priority": "High" if days_until_deadline < 30 else "Medium",
                "deadline": claim_data['appeal_deadline'],
                "description": f"Appeal deadline in {days_until_deadline} days"
            })

        if claim_data.get('missing_pa'):
            steps.append({
                "action": "Obtain Prior Authorization",
                "priority": "High",
                "deadline": "ASAP",
                "description": "Retroactive PA may be possible - contact payer"
            })

        steps.append({
            "action": "Review Documentation",
            "priority": "Medium",
            "deadline": "Before resubmission",
            "description": "Ensure all supporting documents are complete"
        })

        if claim_data['denial_code'] in ['CO-50', 'CO-97']:
            steps.append({
                "action": "Provider Education",
                "priority": "Low",
                "deadline": "Within 30 days",
                "description": "Review coding and billing practices to prevent future denials"
            })

        return steps
