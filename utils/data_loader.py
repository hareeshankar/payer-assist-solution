import json
import os

class DataLoader:
    """Utility class to load mock data from JSON files"""

    def __init__(self):
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

    def load_members(self):
        with open(os.path.join(self.data_dir, 'members.json'), 'r') as f:
            return json.load(f)

    def load_claims(self):
        with open(os.path.join(self.data_dir, 'claims.json'), 'r') as f:
            return json.load(f)

    def load_prior_auths(self):
        with open(os.path.join(self.data_dir, 'prior_auths.json'), 'r') as f:
            return json.load(f)

    def load_clinical_policies(self):
        with open(os.path.join(self.data_dir, 'clinical_policies.json'), 'r') as f:
            return json.load(f)
