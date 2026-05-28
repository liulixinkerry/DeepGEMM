from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_NAME = "deep_gemm_official"


def test_official_package_uses_non_conflicting_python_namespace():
    setup_py = (ROOT / "setup.py").read_text()

    assert (ROOT / PACKAGE_NAME).is_dir()
    assert not (ROOT / "deep_gemm").is_dir()
    assert f"name='{PACKAGE_NAME}'" in setup_py
    assert f"CUDAExtension(name='{PACKAGE_NAME}._C'" in setup_py
    assert f"'{PACKAGE_NAME}': [" in setup_py
    assert f"Path(current_dir) / '{PACKAGE_NAME}' / '__init__.py'" in setup_py


def test_development_scripts_target_renamed_package_directory():
    develop_sh = (ROOT / "develop.sh").read_text()
    cmake_lists = (ROOT / "CMakeLists.txt").read_text()

    assert f"{PACKAGE_NAME}/include" in develop_sh
    assert f"{PACKAGE_NAME}/include" in cmake_lists
    assert " deep_gemm/include" not in cmake_lists
