#requirement_matcher.py
import re

from typing import Dict, List, Tuple


class RequirementMatcher:
    """Advanced requirement matching with fuzzy matching and synonyms"""

    # Common synonyms and variations
    SYNONYMS = {
        'python': ['python', 'py', 'python programming', 'python development'],
        'java': ['java', 'java programming', 'java development'],
        'machine learning': ['machine learning', 'ml', 'predictive modeling', 'statistical modeling'],
        'deep learning': ['deep learning', 'neural networks', 'dl'],
        'sql': ['sql', 'structured query language', 'database queries', 'mysql', 'postgresql'],
        'aws': ['aws', 'amazon web services', 'amazon cloud'],
        'docker': ['docker', 'containerization', 'containers'],
        'kubernetes': ['kubernetes', 'k8s', 'container orchestration'],
        'react': ['react', 'reactjs', 'react.js'],
        'communication': ['communication', 'communicating', 'presentation', 'presenting'],
        'leadership': ['leadership', 'leading', 'mentoring', 'team management'],
    }

    def __init__(self):
        self.skill_variations = self._build_skill_map()

    def _build_skill_map(self) -> Dict[str, List[str]]:
        """Build a reverse mapping from variations to canonical skills"""
        skill_map = {}
        for canonical, variations in self.SYNONYMS.items():
            for variation in variations:
                skill_map[variation.lower()] = canonical
        return skill_map

    def normalize_skill(self, skill: str) -> str:
        """Normalize a skill to its canonical form"""
        skill_lower = skill.lower().strip()
        return self.skill_variations.get(skill_lower, skill_lower)

    def extract_skills_from_text(self, text: str) -> set:
        """Extract all mentioned skills from text"""
        text_lower = text.lower()
        found_skills = set()

        # Check all known skill variations
        for variation, canonical in self.skill_variations.items():
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(variation) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(canonical)

        return found_skills

    def fuzzy_match_skill(self, required_skill: str, resume_text: str) -> Tuple[bool, str]:
        """
        Check if a required skill is present in resume with fuzzy matching
        Returns: (is_matched, evidence_text)
        """
        resume_lower = resume_text.lower()
        required_lower = required_skill.lower().strip()

        # Normalize the required skill
        normalized_required = self.normalize_skill(required_lower)

        # Extract all skills from resume
        resume_skills = self.extract_skills_from_text(resume_text)

        # Check if normalized skill is in resume
        if normalized_required in resume_skills:
            # Find the actual text that matched
            evidence = self._find_evidence(required_skill, resume_text)
            return True, evidence

        # Fallback: direct substring match
        if required_lower in resume_lower:
            evidence = self._find_evidence(required_skill, resume_text)
            return True, evidence

        return False, ""

    def _find_evidence(self, skill: str, text: str) -> str:
        """Find a concise sentence that mentions the skill"""
        skill_lower = skill.lower()

        # Split on newlines and bullets to get individual lines
        lines = re.split(r'\n|•', text)

        for line in lines:
            line = line.strip()
            if skill_lower in line.lower() and len(line) > 10:
                # Truncate if too long
                if len(line) > 150:
                    # Try to break at a natural point
                    truncated = line[:150]
                    last_space = truncated.rfind(' ')
                    if last_space > 100:
                        line = truncated[:last_space] + '...'
                    else:
                        line = truncated + '...'
                return line

        return f"Found: {skill}"

    def calculate_detailed_match(self, job_analysis: dict, resume: str) -> dict:
        """
        Calculate detailed matching with evidence
        """
        required_tech_skills = job_analysis.get('required_technical_skills', [])
        required_soft_skills = job_analysis.get('required_soft_skills', [])
        all_required_skills = required_tech_skills + required_soft_skills

        matched_skills = []
        missing_skills = []
        partial_matches = []

        for skill in all_required_skills:
            is_matched, evidence = self.fuzzy_match_skill(skill, resume)

            if is_matched:
                matched_skills.append({
                    'skill': skill,
                    'evidence': evidence
                })
            else:
                # Check for partial matches (e.g., "Python" when "Python programming" required)
                skill_words = set(skill.lower().split())
                # Remove common stop words
                stop_words = {'and', 'or', 'the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with'}
                skill_words = skill_words - stop_words

                resume_lower = resume.lower()

                # Find which words are present
                found_words = [word for word in skill_words if word in resume_lower]
                missing_words = [word for word in skill_words if word not in resume_lower]

                if found_words:
                    # Get evidence for the found words
                    evidence = self._find_evidence(found_words[0], resume)

                    partial_matches.append({
                        'skill': skill,
                        'evidence': evidence,
                        'found_keywords': found_words,
                        'missing_keywords': missing_words,
                        'reason': f"Found {len(found_words)}/{len(skill_words)} key terms: {', '.join(found_words[:3])}"
                    })
                else:
                    missing_skills.append(skill)

        # Calculate scores
        total_required = len(all_required_skills)
        full_matches = len(matched_skills)
        partial_count = len(partial_matches)

        # Full match percentage
        match_percentage = (full_matches / total_required * 100) if total_required > 0 else 0

        # Weighted score (full matches = 1.0, partial = 0.5)
        weighted_score = ((full_matches + partial_count * 0.5) / total_required * 100) if total_required > 0 else 0

        return {
            'match_percentage': round(match_percentage, 1),
            'weighted_match_percentage': round(weighted_score, 1),
            'total_required_skills': total_required,
            'full_matches': full_matches,
            'partial_matches': partial_count,
            'missing_count': len(missing_skills),
            'matched_skills': matched_skills,
            'partial_match_details': partial_matches,
            'missing_skills': missing_skills,
            'technical_match': self._calculate_category_match(required_tech_skills, matched_skills),
            'soft_skills_match': self._calculate_category_match(required_soft_skills, matched_skills)
        }

    def _calculate_category_match(self, category_skills: List[str], matched_skills: List[dict]) -> dict:
        """Calculate match percentage for a specific category"""
        if not category_skills:
            return {'percentage': 0, 'matched': 0, 'total': 0}

        matched_in_category = sum(
            1 for match in matched_skills
            if match['skill'] in category_skills
        )

        return {
            'percentage': round(matched_in_category / len(category_skills) * 100, 1),
            'matched': matched_in_category,
            'total': len(category_skills)
        }