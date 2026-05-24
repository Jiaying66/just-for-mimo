from dataclasses import dataclass
from .llm import MiMoClient

@dataclass
class AgentResult:
    plan: str
    review: str
    patch: str
    report: str

class MultiAgentOrchestrator:
    def __init__(self, llm: MiMoClient | None = None):
        self.llm = llm or MiMoClient()

    def run_review(self, files: dict[str, str], diff: str, test_log: str) -> AgentResult:
        context = "\n\n".join(f"## {name}\n```\n{body}\n```" for name, body in files.items())
        plan = self.llm.chat([
            {"role": "system", "content": "You are Planner Agent. Create a precise code-review plan."},
            {"role": "user", "content": f"Diff:\n{diff}\n\nFiles:\n{context[:20000]}"},
        ])
        review = self.llm.chat([
            {"role": "system", "content": "You are Reviewer Agent. Find bugs, risks, missing tests and docs issues."},
            {"role": "user", "content": f"Plan:\n{plan}\n\nTest log:\n{test_log}\n\nFiles:\n{context[:20000]}"},
        ])
        patch = self.llm.chat([
            {"role": "system", "content": "You are Fixer Agent. Return a minimal unified diff patch only when confident."},
            {"role": "user", "content": f"Review:\n{review}\n\nRepo context:\n{context[:20000]}"},
        ])
        report = f"# MiMo Repo Agent Report\n\n## Plan\n{plan}\n\n## Review\n{review}\n\n## Suggested Patch\n```diff\n{patch}\n```\n"
        return AgentResult(plan, review, patch, report)
