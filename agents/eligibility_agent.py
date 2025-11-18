import streamlit as st
import time
from utils.data_loader import DataLoader

class EligibilityAgent:
    """Agent for checking member eligibility and benefits"""

    def __init__(self):
        self.data_loader = DataLoader()
        self.members = self.data_loader.load_members()

    def simulate_step(self, message, duration=0.8):
        """Simulate agent thinking with a progress message"""
        with st.status(message, expanded=True) as status:
            time.sleep(duration)
            status.update(label=f"✓ {message}", state="complete")

    def check_eligibility(self, member_id):
        """Check member eligibility"""
        self.simulate_step(f"Validating member eligibility for {member_id}...")
        return self.members.get(member_id)

    def verify_benefits(self, member_id):
        """Verify member benefits"""
        self.simulate_step(f"Retrieving benefit details for {member_id}...")
        member = self.members.get(member_id)
        if member:
            return {
                "plan": member.get("plan"),
                "coverage": member.get("coverage_details"),
                "deductible": member.get("deductible"),
                "oop_max": member.get("oop_max"),
                "copays": member.get("copays")
            }
        return None

    def check_service_coverage(self, member_id, service_type):
        """Check if a specific service is covered"""
        self.simulate_step(f"Checking coverage for {service_type}...")
        member = self.members.get(member_id)
        if member:
            coverage = member.get("coverage_details", {})
            service_map = {
                "medical": coverage.get("medical"),
                "pharmacy": coverage.get("pharmacy"),
                "dental": coverage.get("dental"),
                "vision": coverage.get("vision")
            }
            return service_map.get(service_type.lower(), "Unknown")
        return None
