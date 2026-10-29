"""Unit tests for the Obsidian → GitHub conversion (python3 -m unittest discover -s scripts)."""

import unittest

import build_views as bv


class MathTest(unittest.TestCase):
    def test_inline(self):
        self.assertEqual(bv.convert_math(["Пусть $f\\in C(G)$."]), ["Пусть $`f\\in C(G)`$."])

    def test_escaped_dollar_and_code(self):
        self.assertEqual(bv.convert_math(["cost \\$5, `$x$`"]), ["cost \\$5, `$x$`"])

    def test_display_block_in_callout(self):
        got = bv.convert_math(["> $$", "> x^2", "> $$"])
        self.assertEqual(got, ["> ```math", "> x^2", "> ```"])

    def test_single_line_display(self):
        self.assertEqual(bv.convert_math(["$$a=b$$"]), ["```math", "a=b", "```"])

    def test_table_pipes(self):
        self.assertEqual(bv.convert_math(["| $|x|$ | y |"]), ["| $`\\vert x\\vert `$ | y |"])


class CalloutTest(unittest.TestCase):
    def test_definition_becomes_labelled_quote(self):
        got = bv.convert_callouts(["> [!definition] Определение 1.1.1", "> текст"])
        self.assertEqual(got, ["> **Определение 1.1.1**", ">", "> текст"])

    def test_folded_proof_becomes_details(self):
        got = bv.convert_callouts(["> [!proof]- Доказательство", "> шаг"])
        self.assertEqual(got, ["<details>", "<summary><b>Доказательство</b></summary>", "", "шаг", "",
                               "</details>"])

    def test_warning_becomes_alert(self):
        got = bv.convert_callouts(["> [!warning] ⟦T-L01P19⟧ Описка", "> текст"])
        self.assertEqual(got, ["> [!WARNING]", "> **⟦T-L01P19⟧ Описка**", ">", "> текст"])


class SlugTest(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(bv.github_slug("Этап 2 — сверка с рендерами"), "этап-2--сверка-с-рендерами")


if __name__ == "__main__":
    unittest.main()
