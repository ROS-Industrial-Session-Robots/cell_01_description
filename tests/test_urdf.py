"""Integrity tests for the cell 01 URDF/xacro description.

Run from the repo root: pytest tests
"""
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
COMPOSER = "cell_01.urdf.xacro"
PREFIXES = ["", "cell1_"]


def expand(prefix: str) -> str:
    args = [f"prefix:={prefix}"] if prefix else []
    return subprocess.run(
        ["xacro", COMPOSER, *args],
        cwd=REPO / "urdf", capture_output=True, text=True, check=True,
    ).stdout


@pytest.fixture(params=PREFIXES, ids=["no_prefix", "prefix"])
def urdf(request, tmp_path: Path) -> tuple[str, Path]:
    path = tmp_path / "cell_01.urdf"
    path.write_text(expand(request.param))
    return request.param, path


def test_urdf_is_syntactically_valid(urdf: tuple[str, Path]) -> None:
    if shutil.which("check_urdf") is None:
        pytest.skip("check_urdf not installed (apt install liburdfdom-tools)")
    result = subprocess.run(["check_urdf", str(urdf[1])], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_names_carry_prefix(urdf: tuple[str, Path]) -> None:
    prefix, path = urdf
    root = ET.parse(path).getroot()
    names = [
        e.get("name") for e in root.iter()
        if e.tag in ("link", "joint", "material") and e.get("name") != "world"
    ]
    assert names
    assert all(n.startswith(prefix) for n in names), [n for n in names if not n.startswith(prefix)]


def test_joint_limits_are_plausible(urdf: tuple[str, Path]) -> None:
    for joint in ET.parse(urdf[1]).getroot().findall("joint"):
        if joint.get("type") in ("revolute", "prismatic"):
            limit = joint.find("limit")
            assert limit is not None, joint.get("name")
            assert float(limit.get("lower")) < float(limit.get("upper")), joint.get("name")


def test_inertias_are_physically_plausible(urdf: tuple[str, Path]) -> None:
    for link in ET.parse(urdf[1]).getroot().findall("link"):
        inertial = link.find("inertial")
        if inertial is None:
            continue
        assert float(inertial.find("mass").get("value")) > 0, link.get("name")
        i = inertial.find("inertia")
        ixx, iyy, izz = (float(i.get(k)) for k in ("ixx", "iyy", "izz"))
        assert min(ixx, iyy, izz) > 0, link.get("name")
        assert ixx + iyy >= izz and ixx + izz >= iyy and iyy + izz >= ixx, link.get("name")
