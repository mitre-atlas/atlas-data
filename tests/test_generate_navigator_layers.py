import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml


@pytest.mark.parametrize(
    ("input_args", "expected_input"),
    [
        pytest.param([], "dist/ATLAS-latest.yaml", id="default-latest"),
        pytest.param(
            ["-i", "dist/ATLAS.yaml"], "dist/ATLAS.yaml", id="explicit-legacy"
        ),
    ],
)
def test_matrix_layer_uses_selected_dataset(tmp_path, input_args, expected_input):
    repo_root = Path(__file__).resolve().parents[1]
    dataset = yaml.safe_load((repo_root / expected_input).read_text(encoding="utf-8"))
    expected_version = dataset.get("collection", dataset)["version"]

    subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.generate_navigator_layers",
            "--layer",
            "matrix",
            "-o",
            str(tmp_path),
            *input_args,
        ],
        cwd=repo_root,
        check=True,
    )

    layer_file = tmp_path / "default-navigator-layers" / "atlas_layer_matrix.json"
    layer = json.loads(layer_file.read_text(encoding="utf-8"))
    metadata = {item["name"]: item["value"] for item in layer["metadata"]}
    assert metadata["atlas_data_version"] == str(expected_version)
