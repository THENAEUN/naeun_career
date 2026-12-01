"""Regression checks for the Markdown-to-HTML archive and update cycle."""
import base64
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import unicodedata

REPOSITORY = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('archive_builder_under_test', REPOSITORY/'scripts/archive_builder.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aCfoAAAAASUVORK5CYII=')


class LinkAndImageTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.root_patch = patch.object(builder, 'ROOT', self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        (self.root/'sources').mkdir()
        (self.root/'README.md').write_text('# Index\n', encoding='utf-8')

    def test_relative_and_percent_encoded_image_with_spaces_and_parentheses(self):
        path = self.root/'sources/award (1).png'
        path.write_bytes(PNG)
        for target in ['<../sources/award (1).png>', '../sources/award%20%281%29.png']:
            with self.subTest(target=target):
                body = '![상장]('+target+')'
                media = builder.media_descriptors(body, 'activities/achievements.md')
                self.assertEqual(media[0]['canonical_path'], 'sources/award (1).png')
                self.assertTrue(media[0]['embedded_in_html'])
                rendered = builder.render(body, 'activities/achievements.md', {})
                self.assertIn('<figure>', rendered)
                self.assertIn('data:image/png;base64,', rendered)
                self.assertNotIn('missing-image', rendered)

    def test_hangul_filename_normalization_keeps_actual_file_path(self):
        actual = unicodedata.normalize('NFD', '상장.png')
        (self.root/'sources'/actual).write_bytes(PNG)
        path, _ = builder.resolve('activities/achievements.md', '../sources/상장.png')
        self.assertEqual(path, 'sources/'+actual)

    def test_missing_photo_is_visible_and_does_not_block_document_validation(self):
        body = '![추가할 사진](../sources/later.png)\n[목록](../README.md)'
        builder.validate_links({'activities/achievements.md':body})
        rendered = builder.render(body, 'activities/achievements.md', {})
        self.assertIn('data-missing-image="true"', rendered)
        self.assertIn('sources/later.png', rendered)
        self.assertEqual(builder.media_descriptors(body, 'activities/achievements.md')[0]['availability'], 'missing')

    def test_all_missing_document_links_are_reported_together(self):
        with self.assertRaises(ValueError) as error:
            builder.validate_links({'a.md':'[one](missing-one.md)', 'activities/b.md':'[two](missing-two.md)'})
        message = str(error.exception)
        self.assertIn('a.md -> missing-one.md', message)
        self.assertIn('activities/b.md -> missing-two.md', message)

    def test_instruction_examples_are_not_resolved_as_real_links(self):
        body = '`![예시](<../sources/없는 사진.png>)`\n```markdown\n[예시](missing.md)\n```'
        builder.validate_links({'EDITING.md':body})
        self.assertEqual(builder.media_descriptors(body, 'EDITING.md'), [])
        rendered = builder.render(body, 'EDITING.md', {})
        self.assertNotIn('<img ', rendered)
        self.assertIn('&lt;../sources/', rendered)

    def test_encoded_parent_directory_cannot_escape_repository(self):
        for target in ['../../outside.md', '%2e%2e/%2e%2e/outside.md', '%2Fetc/passwd']:
            with self.subTest(target=target), self.assertRaises(ValueError):
                builder.resolve('activities/achievements.md', target)

    def test_external_links_keep_query_and_escape_html_attributes(self):
        rendered = builder.inline('[repo](https://example.invalid/path?a=1&b=2)', 'README.md', {})
        self.assertIn('href="https://example.invalid/path?a=1&amp;b=2"', rendered)

    def test_four_column_table_keeps_empty_last_role_cell(self):
        body = '|대회|시기|수상|역할|\n|---|---|---|---|\n|학생상|2025|수상||'
        rendered = builder.render(body, 'activities/achievements.md', {})
        self.assertEqual(rendered.count('<th>'), 4)
        self.assertEqual(rendered.count('<td>'), 4)
        self.assertIn('<td></td>', rendered)


class UpdateCycleTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)/'archive'
        shutil.copytree(REPOSITORY, self.root, ignore=shutil.ignore_patterns('.git', '__pycache__', '.DS_Store'))

    def run_builder(self, *args):
        return subprocess.run([sys.executable, 'scripts/build_html.py', *args], cwd=self.root,
                              text=True, capture_output=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))

    def test_source_edit_is_detected_and_regenerated_without_duplicate_records(self):
        first = self.run_builder()
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(self.run_builder('--check').returncode, 0)
        profile = self.root/'profile.md'
        profile.write_text(profile.read_text(encoding='utf-8')+'\n자동 갱신 회귀 검사 문장\n', encoding='utf-8')
        stale = self.run_builder('--check')
        self.assertEqual(stale.returncode, 1, stale.stderr)
        self.assertIn('STALE:', stale.stderr)
        self.assertEqual(self.run_builder().returncode, 0)
        self.assertEqual(self.run_builder('--check').returncode, 0)
        html = (self.root/'docs/index.html').read_text(encoding='utf-8')
        self.assertIn('자동 갱신 회귀 검사 문장', html)
        self.assertEqual(html.count('data-record-id="profile:main"'), 1)
        before = {name:(self.root/name).read_bytes() for name in builder.GENERATED}
        self.assertEqual(self.run_builder().returncode, 0)
        self.assertEqual(before, {name:(self.root/name).read_bytes() for name in builder.GENERATED})

    def test_duplicate_experience_id_still_fails_with_both_file_paths(self):
        shutil.copyfile(self.root/'profile.md', self.root/'activities/duplicate-profile.md')
        result = self.run_builder()
        self.assertEqual(result.returncode, 2)
        self.assertIn('Duplicate record_id', result.stderr)
        self.assertIn('profile.md', result.stderr)
        self.assertIn('activities/duplicate-profile.md', result.stderr)

    def test_old_download_copy_can_remain_after_browser_upload(self):
        # Browser uploads add the corrected name but do not remove the old copy.
        (self.root/'scripts/archive_builder (1).py').write_text("raise RuntimeError('unused download copy')\n", encoding='utf-8')
        result = self.run_builder()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.run_builder('--check').returncode, 0)


if __name__ == '__main__':
    unittest.main()
