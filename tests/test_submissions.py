"""Submission routing checks; never import or execute a submitted package."""
import unittest
from test_library import lib, SKILL


class SubmissionTests(unittest.TestCase):
    def setUp(self):
        self.catalog = lib.read_json(SKILL / 'catalog.json')

    def test_research_never_bypasses_free_or_offline_constraints(self):
        for constraints in ({'budget': 'free'}, {'offline': True}):
            with self.subTest(constraints=constraints):
                result = lib.route(self.catalog, '', workflow='research', **constraints)
                matches = {row['id']: row for row in result['matches']}
                self.assertEqual(set(matches), {'gemini-api-cli', 'firecrawl-search'})
                self.assertTrue(all(row['excluded'] for row in matches.values()))
                alternative = next(r for r in result['free_alternatives'] if r['id'] == 'public-source-research')
                self.assertIn('Internet for new web evidence; supplied material only when offline', alternative['requirements'])
                self.assertFalse(alternative['runtime_verified'])

    def test_script_can_stay_local_and_cloud_shots_need_an_explicit_choice(self):
        result = lib.route(self.catalog, '', workflow='spoken-script', offline=True, budget='free')
        self.assertEqual([r['id'] for r in result['matches'] if not r['excluded']], ['video-scriptwriter'])
        result = lib.route(self.catalog, '', workflow='gemini-shots', budget='free')
        self.assertTrue(result['matches'][0]['excluded'])
        self.assertIn('local-video', {r['id'] for r in result['free_alternatives']})
        for identity in ('video-scriptwriter', 'video-production', 'gemini-api-cli', 'firecrawl-search', 'gemini-omni-flash-api'):
            entry = next(e for e in self.catalog['entries'] if e['id'] == identity)
            self.assertFalse(entry['runtime_verified'])
            self.assertEqual(entry['admission']['review']['decision'], 'accept')


if __name__ == '__main__':
    unittest.main()
