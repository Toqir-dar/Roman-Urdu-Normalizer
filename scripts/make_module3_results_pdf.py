"""Module 3 frozen (run2) results PDF."""
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parents[1] / "docs" / "module3_results.pdf"


class Report(FPDF):
    def header(self) -> None:
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(90, 90, 90)
        self.cell(0, 8, "Group 3 - Roman Urdu Normalizer / Module 3 Results (run2)", align="L")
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

    def table(self, headers: list[str], rows: list[list[str]], col_widths: list[float]) -> None:
        self.set_font("Helvetica", "B", 8)
        self.set_fill_color(230, 230, 230)
        self.set_x(self.l_margin)
        for h, w in zip(headers, col_widths):
            self.cell(w, 7, h, border=1, fill=True, align="C")
        self.ln()
        self.set_font("Helvetica", "", 8)
        for i, row in enumerate(rows):
            fill = i % 2 == 1
            if fill:
                self.set_fill_color(245, 245, 245)
            self.set_x(self.l_margin)
            for val, w in zip(row, col_widths):
                self.cell(w, 6.5, val, border=1, fill=fill, align="C")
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
    pdf._text(7, "Module 3: Frozen QLoRA Results (run2)")
    pdf.ln(2)
    pdf.body(
        "Canonical fine-tune: Qwen2.5-1.5B-Instruct + QLoRA adapter "
        "adapters/normalize_qwen15_run2. Default product backend: hybrid. "
        "Eval uses all rows with 95% bootstrap CIs (results/eval/run2)."
    )

    pdf.h2("1. Frozen setup")
    pdf.bullet("Base: Qwen/Qwen2.5-1.5B-Instruct | QLoRA rank/alpha/dropout 32/64/0.1")
    pdf.bullet("Train mix: capped templated + social gold + limited silver + Dakshina x2 + noise aug")
    pdf.bullet("Loss: answer-only | LR 1e-4 | early stopping | T4-safe batch 4 + grad checkpoint")
    pdf.bullet("Adapter: adapters/normalize_qwen15_run2 (frozen on main)")
    pdf.bullet("Backends: rules | llm | guarded (~noop) | hybrid")

    pdf.h2("2. Primary results (full splits)")
    pdf.table(
        ["Split", "Backend", "n", "CER", "WER", "P(WER>rules)"],
        [
            ["test_social", "rules", "297", "0.0305", "0.1041", "-"],
            ["test_social", "llm", "297", "0.0533", "0.1679", "0.00"],
            ["test_social", "hybrid", "297", "0.0412", "0.1363", "0.00"],
            ["test_real", "rules", "394", "0.0546", "0.1872", "-"],
            ["test_real", "llm", "394", "0.0533", "0.1400", "1.00"],
            ["test_real", "hybrid", "394", "0.0554", "0.1676", "1.00"],
            ["test_social_uci", "rules", "186", "0.0619", "0.2255", "-"],
            ["test_social_uci", "llm", "186", "0.0657", "0.2151", "0.88"],
            ["test_social_uci", "hybrid", "186", "0.0662", "0.2177", "0.90"],
        ],
        [32, 22, 14, 22, 22, 30],
    )

    pdf.h2("3. Verdict")
    pdf.bullet("test_real (primary gold): llm beats rules on WER (P=1.0); CER slightly better.")
    pdf.bullet("test_social: rules remain best; hybrid improves over raw llm but not over rules.")
    pdf.bullet("Default backend hybrid for mixed text; prefer llm on real, rules on social.")
    pdf.bullet("Module 2 human audit: 40/40 = 100% agreement with Claude social gold sample.")

    pdf.h2("4. Next modules")
    pdf.bullet("Module 4 word LID (UR/EN/NE)")
    pdf.bullet("Module 5 confidence / abstain using mean_logprob")
    pdf.bullet("Module 6 transliteration to Urdu script")
    pdf.bullet("Module 7 downstream sentiment F1")

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(80, 80, 80)
    pdf._text(
        5,
        "Group 3: Abrar Ali, Sharjeel Anjum, Mian Ahmad Mehmood, Toqir Dar. "
        "See also docs/module3_results.md and results/eval/run2/summary.md.",
    )

    pdf.output(str(OUT))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
