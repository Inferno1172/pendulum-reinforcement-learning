import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "partB_DQN.ipynb"
CLEANED = ROOT / "partB_DQN_cleaned.ipynb"


def load_notebook(path):
    return json.loads(path.read_text(encoding="utf-8"))


def joined_source(cell):
    source = cell.get("source", [])
    return source if isinstance(source, str) else "".join(source)


def test_cleaned_notebook_exists_and_is_valid_v4():
    assert CLEANED.is_file()
    notebook = load_notebook(CLEANED)
    assert notebook["nbformat"] == 4
    assert any(cell["cell_type"] == "markdown" for cell in notebook["cells"])
    assert any(cell["cell_type"] == "code" for cell in notebook["cells"])


def test_source_notebook_hash_is_recorded_without_modification():
    notebook = load_notebook(CLEANED)
    expected = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    assert notebook["metadata"]["cleanup"]["source_sha256"] == expected
    assert notebook["metadata"]["cleanup"]["source_notebook"] == SOURCE.name


def test_required_scientific_caveats_are_explicit():
    notebook = load_notebook(CLEANED)
    markdown = "\n".join(
        joined_source(cell) for cell in notebook["cells"]
        if cell["cell_type"] == "markdown"
    ).lower()
    required_phrases = [
        "single training seed",
        "scoped configuration optimisation",
        "not conclusively superior",
        "did not achieve satisfactory balancing",
        "standard dqn viability",
    ]
    for phrase in required_phrases:
        assert phrase in markdown
    for gravity in ["$g=10$", "$g=0$", "$g=-10$", "$g=15$"]:
        assert gravity in markdown


def test_substantive_experiment_code_is_preserved():
    notebook = load_notebook(CLEANED)
    code = "\n".join(
        joined_source(cell) for cell in notebook["cells"]
        if cell["cell_type"] == "code"
    )
    markers = [
        '"standard_dqn"',
        '"double_dqn"',
        '"dueling_dqn"',
        '"dueling_double_dqn"',
        'run_gravity_condition(\n    "default"',
        'run_gravity_condition(\n    "zero_gravity"',
        'run_gravity_condition(\n    "anti_gravity"',
        'run_gravity_condition(\n    "supergravity"',
        "FINAL_EVALUATION_SEEDS",
        "save_gravity_demo",
        "saved_weight_verification",
    ]
    for marker in markers:
        assert marker in code


def test_baseline_configuration_precedes_first_use():
    notebook = load_notebook(CLEANED)
    code_cells = [
        joined_source(cell) for cell in notebook["cells"]
        if cell["cell_type"] == "code"
    ]
    definition_index = next(
        index for index, source in enumerate(code_cells)
        if "BASELINE_EVALUATION_SEEDS =" in source
        and "BASELINE_CONFIG =" in source
    )
    use_index = next(
        index for index, source in enumerate(code_cells)
        if "random_baseline_results =" in source
    )
    assert definition_index < use_index


def test_no_saved_error_outputs():
    notebook = load_notebook(CLEANED)
    errors = [
        output
        for cell in notebook["cells"]
        if cell["cell_type"] == "code"
        for output in cell.get("outputs", [])
        if output.get("output_type") == "error"
    ]
    assert errors == []


def test_local_model_and_video_artifacts_exist():
    expected = [
        ROOT / "saved_models/gravity_models/double_dqn_5_actions_default.weights.h5",
        ROOT / "saved_models/gravity_models/double_dqn_5_actions_zero_gravity.weights.h5",
        ROOT / "saved_models/gravity_models/double_dqn_5_actions_anti_gravity.weights.h5",
        ROOT / "saved_models/gravity_models/double_dqn_5_actions_supergravity.weights.h5",
        ROOT / "demonstration_videos/default_demo.mp4",
        ROOT / "demonstration_videos/zero_gravity_demo.mp4",
        ROOT / "demonstration_videos/anti_gravity_demo.mp4",
        ROOT / "demonstration_videos/supergravity_demo.mp4",
    ]
    assert all(path.is_file() for path in expected)


def test_cleaned_notebook_is_materially_less_fragmented():
    source = load_notebook(SOURCE)
    cleaned = load_notebook(CLEANED)
    assert len(cleaned["cells"]) <= 190
    assert len(cleaned["cells"]) < len(source["cells"])
    source_code = sum(cell["cell_type"] == "code" for cell in source["cells"])
    cleaned_code = sum(cell["cell_type"] == "code" for cell in cleaned["cells"])
    assert cleaned_code == source_code


def test_every_original_code_cell_and_saved_output_is_preserved_exactly():
    source = load_notebook(SOURCE)
    cleaned = load_notebook(CLEANED)

    def fingerprints(notebook):
        return Counter(
            json.dumps(
                {
                    "source": cell.get("source", []),
                    "outputs": cell.get("outputs", []),
                },
                ensure_ascii=False,
                sort_keys=True,
            )
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )

    assert fingerprints(cleaned) == fingerprints(source)


def test_all_code_cells_are_valid_python():
    notebook = load_notebook(CLEANED)
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        source = joined_source(cell)
        filtered = "\n".join(
            line for line in source.splitlines()
            if not line.lstrip().startswith(("%", "!"))
        )
        compile(filtered, f"cleaned-cell-{index}", "exec")
