import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase


class TestDatasetGenerator(TestCase):
    def test_generates_dataset_at_project_root(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "scripts").mkdir()
            script = root / "scripts" / "gerar_dataset.py"
            shutil.copy2(Path(__file__).resolve().parents[1] / "scripts" / script.name, script)
            subprocess.run([sys.executable, str(script)], check=True)
            dataset = root / "transacoes.csv"
            self.assertTrue(dataset.is_file())
            self.assertEqual(len(dataset.read_text(encoding="utf-8").splitlines()), 10026)
