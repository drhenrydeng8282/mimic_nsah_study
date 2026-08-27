from pathlib import Path
import re

import pytest

from scripts.convert_manuscript_to_pdf import CSS_EN, convert, preprocess_markdown
from scripts.convert_manuscript_to_docx import build_command


ROOT = Path(__file__).resolve().parents[1]


def read_text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_pdf_converter_uses_stable_dist_directory() -> None:
    script = read_text("scripts/convert_manuscript_to_pdf.py")

    assert 'base = "dist"' in script
    assert "date_dir" not in script
    assert "datetime" not in script


def test_docx_converter_uses_canonical_citeproc_inputs_and_output() -> None:
    command = build_command()

    assert command[:3] == [
        "pandoc",
        "manuscript_non_traumatic_sah_phenotypes_cited.md",
        "--from=markdown",
    ]
    for expected in (
        "--to=docx",
        "--citeproc",
        "--bibliography=references.bib",
        "--csl=journal.csl",
        "--fail-if-warnings",
        "--resource-path=.",
        "--output=docx/manuscript_non_traumatic_sah_phenotypes_en.docx",
    ):
        assert expected in command


def test_pdf_converter_rebuilds_bilingual_manuscript_and_supporting_files() -> None:
    script = read_text("scripts/convert_manuscript_to_pdf.py")

    assert "resolve_citations" in script
    assert "--citeproc" in script
    assert "--fail-if-warnings" in script
    assert "--to=html5" in script
    assert "convert_resolved_html" in script
    for expected in (
        "manuscript_non_traumatic_sah_phenotypes_en.pdf",
        "manuscript_non_traumatic_sah_phenotypes_cn.pdf",
        "electronic_supplementary_material.pdf",
        "strobe_checklist.pdf",
        "record_checklist.pdf",
    ):
        assert expected in script


def test_pdf_converter_keeps_table_rows_on_one_page() -> None:
    script = read_text("scripts/convert_manuscript_to_pdf.py")

    assert "tbody tr {" in script
    assert "break-inside: avoid;" in script
    assert "page-break-inside: avoid;" in script


def test_active_instructions_use_canonical_manuscript_paths() -> None:
    agents = read_text("AGENTS.md")
    prompt = read_text("scripts/prompt_for_regenerating_manuscript.md")

    assert "`dist/manuscript_non_traumatic_sah_phenotypes.md`" in agents
    assert "`dist/pdf/`" in agents
    assert "`dist/manuscript_non_traumatic_sah_phenotypes_cited.md`" in prompt
    assert "dist/YYYYMMDD/manuscript_non_traumatic_sah_phenotypes" not in prompt
    assert "dist/YYYYMMDD/electronic_supplementary_material" not in prompt
    assert "dist/YYYYMMDD/strobe_checklist" not in prompt
    assert "convert_manuscript_to_pdf.py YYYYMMDD" not in prompt


def test_bilingual_manuscripts_and_esm_reference_canonical_figures() -> None:
    english = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cited.md")
    chinese = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cn_cited.md")
    supplement = read_text("dist/electronic_supplementary_material.md")

    for document in (english, chinese, supplement):
        assert "](figures/" in document
        assert "](20260711/figures/" not in document


def test_reviewed_english_abstract_and_frozen_results_are_consistent() -> None:
    english = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cited.md")
    supplement = read_text("dist/electronic_supplementary_material.md")

    abstract = english.split("## Structured abstract", 1)[1].split("**Keywords:**", 1)[0]
    abstract_body = re.sub(r"^### .+$", "", abstract, flags=re.MULTILINE)
    abstract_words = abstract_body.split()
    take_home = english.split("## Take-home message", 1)[1].split("## Structured abstract", 1)[0]
    take_home_words = take_home.split()

    assert 150 <= len(abstract_words) <= 250
    assert len(take_home_words) <= 65
    assert all(f"### {heading}" in abstract for heading in ("Purpose", "Methods", "Results", "Conclusion"))
    assert "### Conclusions" not in abstract

    for expected in (
        "1,186 ICU stays from 1,173",
        "K=2 to K=5",
        "0.856",
        "539 patients in P1, 222 in P2, and 82 in P3",
        "0.605",
        "post hoc exploratory sensitivity analysis",
    ):
        assert expected in english

    for stale in (
        "1,186 patients",
        "K=2 to K=6",
        "0.920",
        "540 patients",
        "221 to P2",
        "prespecified sensitivity",
        "In unadjusted Cox",
        "a priori",
        "before outcome analyses",
        "selected because it provided the best balance",
        "We hypothesized",
    ):
        assert stale not in english

    for required_boundary in (
        "post-outcome exploratory",
        "unadjusted for multiplicity",
        "49.4%",
        "390 of 843 transported patients (46.3%)",
        "stay-level model covariance",
        "not clustered by `subject_id`",
        "no red-cell threshold was applied because eICU transfusion units were heterogeneous",
        "The process-of-care model was rank deficient and was not interpreted",
    ):
        assert required_boundary in english

    assert "—" not in english
    assert "–" not in english

    assert "Supplementary Note 1. Time-to-event analysis boundary" in supplement
    assert "Table S11. Exploratory eICU frozen-assignment" in supplement
    assert "Table S11. Cox" not in supplement
    assert "fig4_external_severity_validation" not in english
    assert "fig_s7_eicu_external_validation" not in supplement
    assert "**Fig. 1** Cohort selection and analysis design" in english
    assert "figures/fig1_cohort_flowchart.png" in english
    assert "figures/fig1_cohort_flowchart.png" not in supplement
    assert "**Fig. S6**" not in supplement


def test_chinese_cited_manuscript_is_aligned_with_reviewed_english_source() -> None:
    english = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cited.md")
    chinese = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cn_cited.md")

    citation_keys = lambda text: set(re.findall(r"@([A-Za-z0-9_:-]+)", text))
    figure_paths = lambda text: re.findall(r"\]\((figures/[^)]+)\)", text)

    assert citation_keys(chinese) == citation_keys(english)
    assert len(citation_keys(chinese)) == 22
    assert figure_paths(chinese) == figure_paths(english)

    for expected in (
        "1,173 例独立患者的 1,186 次 ICU 住院",
        "K=2 至 K=5",
        "0.856",
        "冻结分配将 539 例归入 P1，222 例归入 P2，82 例归入 P3",
        "0.605",
        "1.54（1.06-2.22）",
        "事后、探索性敏感性分析",
        "**图 1** 队列筛选和分析设计",
        "time-to-event 分析边界",
    ):
        assert expected in chinese

    for stale in (
        "开发队列纳入 1,186 例患者",
        "540 例",
        "221 例",
        "0.920",
        "-0.003",
        "Cox",
        "ESM 图 8",
        "fig4_external_severity_validation",
        "作为外部验证队列",
        "预先选择",
        "我们假设",
    ):
        assert stale not in chinese

    for required_boundary in (
        "结局访问后探索性",
        "P 值未经多重性校正",
        "49.4%",
        "390/843 例（46.3%）",
        "ICU 住院层面的模型协方差",
        "未按 `subject_id` 聚类",
        "由于 eICU 输血计量单位不一致，未设置红细胞输注硬排除",
        "秩亏的诊疗过程模型未作推断性解释",
    ):
        assert required_boundary in chinese

    assert chinese.count("—") == 2
    assert "2008—2022年" in chinese
    assert "2014—2015年" in chinese
    assert "–" not in chinese

    assert all(f"### {heading}" in chinese for heading in ("目的", "方法", "结果", "结论"))
    assert "## 声明" in chinese
    assert "## 电子补充材料" in chinese


def test_supplement_does_not_present_rank_deficient_process_model_as_inference() -> None:
    supplement = read_text("dist/electronic_supplementary_material.md")

    assert "Table S10. Implemented exploratory logistic regression" in supplement
    assert "Model 2 aOR" not in supplement
    assert "0.000–inf" not in supplement
    assert "is not presented as an inferential result" in supplement
    assert "390 (46.3%) had missing INR" in supplement


def test_icm_figure_captions_and_disclosure_language_are_complete() -> None:
    english = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cited.md")
    chinese = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cn_cited.md")
    supplement = read_text("dist/electronic_supplementary_material.md")

    assert "**Fig. 1**" in english
    assert "**Fig. 2**" in english
    assert "**Fig. 3**" in english
    assert "**Fig. 1.**" not in english
    assert "**Fig. 2.**" not in english
    assert "**Fig. 3.**" not in english
    assert "black error bars show 95% Wilson confidence intervals" in english
    assert "Hb, hemoglobin" in english
    assert "GCS, Glasgow Coma Scale" in english
    assert "Raw medians and interquartile ranges are reported in Table S9" in english
    assert (
        "MIMIC hospital mortality (a), ICU mortality (c), early anemia (e), "
        "and 0-48 h RBC transfusion (g)" in english
    )
    assert (
        "exploratory eICU frozen-assignment hospital mortality (b), ICU mortality (d), "
        "early anemia (f), and 0-48 h RBC transfusion (h)" in english
    )
    assert "Reportable proportions (a-f; g-h, P2 only)" in english
    assert "Early-anemia denominators are patients with observed hemoglobin" in english
    assert "Frozen assignment placed 539 patients in P1, 222 in P2, and 82 in P3 (Fig. 3)" in english
    assert len(re.findall(r"\]\(figures/fig[1-3]_[^)]+\.png\)", english)) == 3

    assert "**图 1**" in chinese
    assert "**图 2**" in chinese
    assert "**图 3**" in chinese
    assert "**图 1.**" not in chinese
    assert "**图 2.**" not in chinese
    assert "**图 3.**" not in chinese
    assert "黑色误差线表示 95% Wilson 置信区间" in chinese
    assert "原始中位数和四分位距见表 S9" in chinese
    assert "MIMIC 住院死亡率（a）、ICU 死亡率（c）、早期贫血（e）和 0-48 小时红细胞输注（g）" in chinese
    assert "探索性 eICU 冻结分配住院死亡率（b）、ICU 死亡率（d）、早期贫血（f）和 0-48 小时红细胞输注（h）" in chinese
    assert "可报告的比例（a-f；g-h 仅 P2）" in chinese
    assert "早期贫血的分母为有实测血红蛋白的患者" in chinese
    assert "冻结分配将 539 例归入 P1，222 例归入 P2，82 例归入 P3（图 3）" in chinese
    assert len(re.findall(r"\]\(figures/fig[1-3]_[^)]+\.png\)", chinese)) == 3

    assert "**Fig. S1**" in supplement
    assert "**Fig. S5**" in supplement
    assert "**Fig. S6**" not in supplement
    assert "figures/fig1_cohort_flowchart.png" not in supplement
    assert "**Fig. S1.**" not in supplement
    assert "assignment similarities" in supplement
    assert "standardized cluster centers for sensitivity partitions" not in supplement.lower()
    assert "structural admissibility diagnostics" in supplement
    assert "legacy cross-tabulation is not displayed" in supplement
    assert "not confirmatory external validation" in english


def test_esm_tables_define_statistics_references_and_safe_disclosure() -> None:
    supplement = read_text("dist/electronic_supplementary_material.md")

    assert "Other admission types, n (%)" in supplement
    assert "NSAH evidence levels 2-3, n (%)" in supplement
    assert "| Aneurysm diagnosis, n (%) | 87 (7.3%) | Not shown | Not shown | Not shown |" in supplement
    assert "| Aneurysm-securing procedure, n (%) | 234 (19.7%) | Not shown | Not shown | Not shown |" in supplement
    assert "Continuous variables were compared with the Kruskal-Wallis test" in supplement
    assert "Categorical variables were compared with the chi-square test when expected cell counts were adequate" in supplement
    assert "Reference categories were P1, female sex, elective or surgical admission" in supplement
    assert "median [IQR]" in supplement.split("### Table S11.", 1)[1].split(
        "### Table S12.", 1
    )[0]


def test_preprocess_resolves_canonical_relative_figure_path(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript.md"
    manuscript.write_text("![Figure](figures/figure.png)", encoding="utf-8")

    result = preprocess_markdown(manuscript)

    assert f"](file://{tmp_path}/figures/figure.png)" in result


def test_pdf_conversion_refuses_unresolved_pandoc_citations(tmp_path: Path) -> None:
    manuscript = tmp_path / "manuscript.md"
    manuscript.write_text("A claim [@verified_key].\n", encoding="utf-8")

    with pytest.raises(RuntimeError, match="citeproc-resolved"):
        convert(manuscript, tmp_path / "manuscript.pdf", CSS_EN)

    assert not (tmp_path / "manuscript.pdf").exists()
