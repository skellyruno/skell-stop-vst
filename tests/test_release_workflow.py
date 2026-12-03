from __future__ import annotations

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = ROOT / ".github" / "workflows" / "build.yml"


def _step_block(workflow: str, name: str) -> str:
    lines = workflow.splitlines()
    marker = f"      - name: {name}"
    try:
        start = lines.index(marker)
    except ValueError:
        return ""
    end = next(
        (index for index in range(start + 1, len(lines))
         if lines[index].startswith("      - name: ")),
        len(lines),
    )
    return chr(10).join(lines[start:end])


class ReleaseWorkflowPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow = WORKFLOW_PATH.read_text(encoding="utf-8")

    def test_installable_product_artifact_is_private_repository_only(self) -> None:
        block = _step_block(
            self.workflow,
            "Upload installable VST3 bundle and provenance manifest",
        )
        self.assertTrue(block, "Installable VST3 artifact upload step is missing.")
        self.assertIn(
            "if: ${{ github.event.repository.private == true }}",
            block,
        )
        self.assertIn("name: StopDial-Windows-x64-VST3", block)
        self.assertIn("path: package/", block)

    def test_public_repository_run_explains_withheld_product_artifact(self) -> None:
        block = _step_block(
            self.workflow,
            "Explain public-repository artifact withholding",
        )
        self.assertTrue(block, "Public-repository notice step is missing.")
        self.assertIn(
            "if: ${{ github.event.repository.private != true }}",
            block,
        )
        self.assertIn("::notice::", block)
        self.assertIn("withheld because this repository is public", block)

    def test_both_jobs_build_and_verify_the_exact_source_revision(self) -> None:
        self.assertIn(
            "STOPDIAL_SOURCE_COMMIT: ${{ github.event.pull_request.head.sha || github.sha }}",
            self.workflow,
        )
        for job in ("dsp-regression", "windows"):
            with self.subTest(job=job):
                block = self.workflow.split(f"  {job}:\n", 1)[1]
                if job == "dsp-regression":
                    block = block.split("  windows:\n", 1)[0]
                checkout = _step_block(block, "Check out exact source revision")
                self.assertIn("ref: ${{ env.STOPDIAL_SOURCE_COMMIT }}", checkout)
                self.assertIn("persist-credentials: false", checkout)
                verify = _step_block(block, "Verify exact checked-out revision")
                self.assertIn('test "$(git rev-parse HEAD)" = "$STOPDIAL_SOURCE_COMMIT"', verify)
                self.assertLess(block.index(verify), block.index("      - name: Configure"))

    def test_package_provenance_uses_validated_checkout_revision(self) -> None:
        block = _step_block(self.workflow, "Stage and verify one Windows VST3 bundle")
        self.assertIn('--source-commit "$env:STOPDIAL_SOURCE_COMMIT"', block)
        self.assertNotIn('--source-commit "${{ github.sha }}"', block)

    def test_verifier_job_discovers_all_release_contract_tests(self) -> None:
        self.assertIn(
            'python -m unittest discover -s tests -p "test_*.py" -v',
            self.workflow,
        )


if __name__ == "__main__":
    unittest.main()
