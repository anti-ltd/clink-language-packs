import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from training_metadata import verified_training_receipt


class TrainingMetadataTests(unittest.TestCase):
    def test_portable_model_is_bound_to_the_same_training_receipt(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, assets = root/'source', root/'Lexicons'
            source.mkdir(); (assets/'el.mlmodelc/weights').mkdir(parents=True)
            receipt = dict(format=1, code='el', modelVersion='2', sentenceCount=100)
            for key, name in [('vocabularySHA256','el.bpevocab'),
                              ('weightsSHA256','el.mlmodelc/weights/weight.bin'),
                              ('graphSHA256','el.mlmodelc/model.mil'),
                              ('portableSHA256','el.clm')]:
                data = name.encode()
                (assets/name).write_bytes(data)
                receipt[key] = hashlib.sha256(data).hexdigest()
            path = source/'el.training.json'
            path.write_text(json.dumps(receipt))
            self.assertEqual(verified_training_receipt('el', source, assets), receipt)
            (assets/'el.clm').write_bytes(b'a different portable model')
            with self.assertRaisesRegex(ValueError, 'portableSHA256'):
                verified_training_receipt('el', source, assets)
            # Core ML-only bundles remain supported; Android can load the same
            # verified legacy graph and weights when no CLM2 is shipped.
            (assets/'el.clm').unlink()
            self.assertEqual(verified_training_receipt('el', source, assets), receipt)


if __name__ == '__main__':
    unittest.main()
