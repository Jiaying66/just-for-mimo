from pathlib import Path
import typer
from rich.console import Console
from .scanner import RepoScanner
from .agents import MultiAgentOrchestrator
from .reporter import write_report
from .patcher import save_patch, apply_patch

app = typer.Typer(help="MiMo-powered multi-agent repository assistant")
console = Console()

@app.command()
def scan(repo: str = ".", max_files: int = 30, dry_run: bool = True):
    scanner = RepoScanner(repo, max_files=max_files)
    result = MultiAgentOrchestrator().run_review(scanner.files(), scanner.diff(), scanner.test_log())
    report_path = write_report(repo, result.report)
    patch_path = save_patch(repo, result.patch)
    console.print(f"Report written to: {report_path}")
    console.print(f"Patch written to: {patch_path}")
    if not dry_run:
        console.print(apply_patch(Path(repo), patch_path))

@app.command()
def fix(repo: str = ".", issue: str = typer.Option(...), dry_run: bool = True):
    scanner = RepoScanner(repo)
    test_log = scanner.test_log() + f"\nUser issue: {issue}"
    result = MultiAgentOrchestrator().run_review(scanner.files(), scanner.diff(), test_log)
    patch_path = save_patch(repo, result.patch)
    console.print(f"Patch written to: {patch_path}")
    if not dry_run:
        console.print(apply_patch(Path(repo), patch_path))

@app.command("pr-summary")
def pr_summary(repo: str = "."):
    scanner = RepoScanner(repo)
    result = MultiAgentOrchestrator().run_review(scanner.files(), scanner.diff(), "PR summary only")
    console.print(result.report)

if __name__ == "__main__":
    app()
