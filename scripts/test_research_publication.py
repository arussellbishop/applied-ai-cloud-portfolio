import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class ResearchPublication(unittest.TestCase):
    def check(self, value, name='cases.csv', approved=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'scripts').mkdir()
            (root / 'research').mkdir()
            script = root / 'scripts/validate_publication.py'
            shutil.copyfile(Path(__file__).with_name(script.name), script)
            shutil.copyfile(Path(__file__).with_name('review_research_manifest.py'), root / 'scripts' / 'review_research_manifest.py')
            (root / 'research' / name).write_text(value)
            digest = hashlib.sha256((approved or value).encode()).hexdigest()
            script.with_name('reviewed_research.json').write_text(json.dumps({
                'research/cases.csv': {'header': ['id', 'label'], 'sha256': digest}
            }))
            return subprocess.run([sys.executable, script], capture_output=True).returncode

    def test_reviewed_only(self):
        good = 'id,label\n1,ok\n'
        self.assertEqual(self.check(good), 0)
        self.assertEqual(self.check(good, 'other.csv'), 1)
        self.assertEqual(self.check(good, 'private.zip'), 1)
        self.assertEqual(self.check(good + '2,new\n', approved=good), 1)

    def test_unsafe_even_if_digest_matches(self):
        for bad in ['other,label\n', 'id,label\n1\n', 'id,label\n1, =BAD()\n',
                    'id,label\n1,' + 'pass' + 'word' + '=example\n']:
            with self.subTest(case=bad):
                self.assertEqual(self.check(bad), 1)
