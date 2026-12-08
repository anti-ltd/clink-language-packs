"""Exercise release selection without copying production language packs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class ReleaseManifestTests(unittest.TestCase):
    def test_blocked_assets_are_excluded_and_reviewed_packs_are_preserved(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'tools').mkdir()
            (root / 'catalog').mkdir()
            (root / 'Lexicons').mkdir()
            script = root / 'tools/build-release-manifest.py'
            shutil.copy2(Path(__file__).resolve().parents[1] / script.name, script)
            shutil.copy2(Path(__file__).resolve().parents[1] / 'training_metadata.py', script.parent)
            catalogue = {
                'packs': [{'code': 'fil', 'status': 'blocked'},
                          {'code': 'ur_latn', 'status': 'complete'}],
                'imes': [{'code': 'ja_romaji', 'status': 'blocked'}],
            }
            (root / 'catalog/language-wave.json').write_text(json.dumps(catalogue))
            # Historical packs absent from the wave catalogue remain supported.
            for code in ('en', 'ur_latn', 'fil', 'ja_romaji'):
                (root / f'Lexicons/{code}.clex').write_bytes(b'fixture dictionary')
                (root / f'Lexicons/{code}.cngm').write_bytes(b'fixture next-word data')
            model = root / 'Lexicons/fil.mlmodelc'
            model.mkdir()
            (model / 'model.mil').write_text('blocked model')
            predictions = root / 'Lexicons/ur_latn.cpred'
            predictions.write_bytes(b'CPP1' + b'fixture prediction-only followers')
            output = root / 'out'
            result = subprocess.run(
                [sys.executable, str(script), 'vtest', 'owner/repo', str(output)],
                capture_output=True, text=True, check=True,
            )
            manifest = json.loads((output / 'manifest.json').read_text())
            self.assertEqual([p['code'] for p in manifest['packs']], ['en', 'ur_latn'])
            self.assertEqual(len(list((output / 'assets').iterdir())), 5)
            for pack in manifest['packs']:
                self.assertEqual(pack['version'], 'vtest')
                self.assertEqual(len(pack['assets']), 3 if pack['code'] == 'ur_latn' else 2)
                for asset in pack['assets']:
                    self.assertIn('/releases/download/vtest/', asset['url'])
            prediction_asset = next(a for pack in manifest['packs'] for a in pack['assets']
                                    if a['path'] == 'ur_latn.cpred')
            self.assertEqual(prediction_asset['byteCount'], predictions.stat().st_size)
            self.assertEqual((output / 'assets/ur_latn--ur_latn.cpred').read_bytes(), predictions.read_bytes())
            self.assertIn('Skipping blocked language fil', result.stderr)
            self.assertIn('Skipping blocked language ja_romaji', result.stderr)
            predictions.write_bytes(b'CPX1' + b'legacy spelling evidence')
            rejected = subprocess.run(
                [sys.executable, str(script), 'vtest', 'owner/repo', str(root / 'rejected')],
                capture_output=True, text=True,
            )
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn('downloadable prediction context must use CPP1', rejected.stderr)
            self.assertFalse((root / 'rejected/manifest.json').exists())


if __name__ == '__main__':
    unittest.main()
