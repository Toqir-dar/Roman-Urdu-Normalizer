"""Module 3 first fine-tune results PDF."""
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parents[1] / "docs" / "module3_first_finetune_results.pdf"


class Report(FPDF):
    def header(self) -> None:
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(90, 90, 90)
        self.cell(0, 8, "Group 3 - Roman Urdu Normalizer / Module 3 Fine-Tune Results", align="L")
        self.ln(12)

    def footer(self) -> None:
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def _text(self, h: float, text: str) -> None:
        self.multi_cell(0, h, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def h1(self, text: str) -> None:
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(20, 20, 20)
        self._text(9, text)
        self.ln(2)

    def h2(self, text: str) -> None:
        self.ln(3)
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(30, 30, 30)
        self._text(7, text)
        self.ln(1)

    def body(self, text: str) -> None:
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self._text(5.5, text)
        self.ln(1)

    def bullet(self, text: str) -> None:
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self._text(5.5, f"- {text}")

    def mono(self, text: str) -> None:
        self.set_font("Courier", "", 9)
        self.set_text_color(40, 40, 40)
        self._text(5, text)

    def table(self, headers: list[str], rows: list[list[str]], col_widths: list[float]) -> None:
        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(230, 230, 230)
        self.set_x(self.l_margin)
        for h, w in zip(headers, col_widths):
            self.cell(w, 7, h, border=1, fill=True, align="C")
        self.ln()
        self.set_font("Helvetica", "", 9)
        for i, row in enumerate(rows):
            fill = i % 2 == 1
            if fill:
                self.set_fill_color(245, 245, 245)
            self.set_x(self.l_margin)
            for val, w in zip(row, col_widths):
                align = "C" if w < 35 else "L"
                self.cell(w, 6.5, val, border=1, fill=fill, align=align)
            self.ln()
        self.ln(2)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf = Report(format="Letter")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()

    pdf.h1("Group 3 - Roman Urdu Normalizer")
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(20, 20, 20)
    pdf._text(7, "Module 3: First QLoRA Fine-Tuning Results")
    pdf.ln(2)
    pdf.body(
        "Person 3 deliverable: fine-tune Qwen2.5-1.5B-Instruct with QLoRA for noisy "
        "Roman Urdu normalization, then compare against the rule-based baseline."
    )

    pdf.h2("1. Training setup")
    pdf.bullet("Base model: Qwen/Qwen2.5-1.5B-Instruct")
    pdf.bullet("Method: QLoRA (4-bit base load, LoRA adapters)")
    pdf.bullet("LoRA rank / alpha / dropout: 32 / 64 / 0.1")
    pdf.bullet("Learning rate: 2e-4 | Epochs: 3")
    pdf.bullet("Train / dev rows: 40,663 / 4,831")
    pdf.bullet("Hardware: Kaggle GPU T4 | Runtime: ~7.4 hours")
    pdf.bullet("AMP: off (fp32 trainable weights; T4-safe)")
    pdf.bullet("Output adapter: adapters/normalize_qwen15")
    pdf.bullet("Kaggle dataset: toqir123/normalized-qwen")

    pdf.h2("2. Training notes")
    pdf.body(
        "Full SFT run (SMOKE=False) for about 7,626 optimizer steps. "
        "Approximate eval_loss by epoch was ~0.74 / 0.72 / 0.75. "
        "Checkpoints were saved at steps 2542, 5084, and 7626; inference uses the final adapter."
    )

    pdf.h2("3. Smoke inference")
    pdf.body("Example sentence used for a quick qualitative check:")
    pdf.mono("noisy : mujhy kl ghr jana h")
    pdf.mono("gold  : mujhe kal ghar jana hai")
    pdf.mono("rules : mujhe kal ghr jana hai")
    pdf.mono("llm   : mujhe kal ghari jana hai")
    pdf.ln(1)
    pdf.body("The LLM over-corrected ghr to ghari instead of ghar.")

    pdf.h2("4. Primary evaluation (n = 100 per split)")
    pdf.body("Rules vs LoRA LLM on held-out social and real test slices.")
    pdf.table(
        ["Split", "Backend", "n", "CER", "WER"],
        [
            ["test_social", "rules", "100", "0.0281", "0.0948"],
            ["test_social", "llm", "100", "0.0380", "0.1333"],
            ["test_real", "rules", "100", "0.0588", "0.1922"],
            ["test_real", "llm", "100", "0.0828", "0.1761"],
        ],
        [38, 28, 18, 28, 28],
    )

    pdf.h2("5. Hybrid ablation (n = 100)")
    pdf.body(
        "Hybrid keeps trusted rule decisions and asks the LLM only for unknown/weak "
        "tokens, then lexicon-snaps. It did not beat the rules baseline."
    )
    pdf.table(
        ["Split", "Backend", "n", "CER", "WER"],
        [
            ["test_social", "hybrid", "100", "0.0352", "0.1349"],
            ["test_real", "hybrid", "100", "0.0918", "0.2388"],
        ],
        [38, 28, 18, 28, 28],
    )

    pdf.h2("6. Verdict")
    pdf.bullet("Rules remain best on CER for both splits.")
    pdf.bullet("LLM is competitive; slightly better WER on test_real (0.176 vs 0.192).")
    pdf.bullet("Hybrid did not beat rules and worsened test_real.")
    pdf.bullet(
        "First fine-tune is a valid Module 3 deliverable, not a CER win over the strong rules baseline."
    )

    pdf.h2("7. Recommended next steps")
    pdf.bullet("Keep rules as the primary normalizer in reports; show LLM as ablation.")
    pdf.bullet("Optional: retrain on rule-failure rows, or use strict LLM-accept filtering.")
    pdf.bullet("Continue Modules 4-7: word-level LID, confidence/ECE, transliteration, downstream F1.")

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(80, 80, 80)
    pdf._text(
        5,
        "Group 3: Abrar Ali, Sharjeel Anjum, Mian Ahmad Mehmood, Toqir Dar. "
        "Results from branch Testing / Kaggle eval notebook 08.",
    )

    pdf.output(str(OUT))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
