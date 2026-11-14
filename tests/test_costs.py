"""Budget choice and cost-coverage behavior; no provider or model execution."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from test_library import lib, SKILL


class CostTests(unittest.TestCase):
    def setUp(self):
        self.catalog=lib.read_json(SKILL/'catalog.json')
        self.profiles=lib.read_json(SKILL/'runtimes.json')['profiles']

    def test_free_budget_excludes_hosted_film_and_surfaces_real_local_generation(self):
        result=lib.route(self.catalog,'',workflow='generative-film',budget='free')
        paid=[x for x in result['matches'] if x['usage_cost']=='paid']
        self.assertTrue(paid)
        self.assertTrue(all(x['excluded'] and x['reason']=='budget-paid' for x in paid))
        local=next(x for x in result['free_alternatives'] if x['id']=='local-video')
        self.assertEqual(local['kind'],'runtime-route')
        self.assertFalse(local['runtime_verified'])
        self.assertTrue(local['requirements'])
        self.assertEqual(local['sources'][0]['repo'],'Wan-Video/Wan2.1')
        self.assertFalse(next(x for x in result['matches'] if x['id']=='ffmpeg-skill')['excluded'])

    def test_mixed_and_legacy_unknown_cost_do_not_become_free_automatically(self):
        result=lib.route(self.catalog,'',workflow='remotion',budget='free')
        self.assertTrue(result['matches'][0]['excluded'])
        self.assertEqual(result['matches'][0]['reason'],'free-route-selection-required')
        entry=copy.deepcopy(next(e for e in self.catalog['entries'] if e['id']=='ffmpeg-skill'))
        entry.pop('usage_cost')
        legacy={'schema_version':1,'entries':[entry],'workflows':{}}
        lib.validate_catalog(legacy,SKILL,self.profiles)
        result=lib.route(legacy,'ffmpeg-skill',budget='free')
        self.assertTrue(result['matches'][0]['excluded'])
        self.assertEqual(result['matches'][0]['usage_cost'],'unreviewed')

    def test_offline_and_budget_are_separate_constraints(self):
        result=lib.route(self.catalog,'',workflow='avatar',offline=True,budget='free')
        self.assertTrue(all(x['excluded'] for x in result['matches'] if x['id'].startswith('heygen')))
        self.assertIn('local-avatar',{x['id'] for x in result['free_alternatives']})
        result=lib.route(self.catalog,'',workflow='local-edit',offline=True,budget='free')
        self.assertFalse(result['matches'][0]['excluded'])

    def test_missing_unknown_and_wrong_stage_free_coverage_is_rejected(self):
        for options in ([],['missing-route'],['local-planning']):
            with self.subTest(options=options):
                catalog=copy.deepcopy(self.catalog)
                entry=next(e for e in catalog['entries'] if e['id']=='heygen-avatar')
                entry['free_alternatives']=options
                with self.assertRaises(ValueError):lib.validate_catalog(catalog,SKILL,self.profiles)

    def test_uncovered_paid_candidate_cannot_enter_review_or_change_catalog(self):
        original=(SKILL/'catalog.json').read_bytes()
        candidate=copy.deepcopy(self.catalog['entries'][0])
        candidate.update(id='new-paid-route',usage_cost='paid',free_alternatives=[])
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'candidate.json';lib.write_json(path,candidate)
            with self.assertRaisesRegex(ValueError,'explicit free alternative'):
                lib.intake(path,self.catalog,SKILL,self.profiles)
        self.assertEqual((SKILL/'catalog.json').read_bytes(),original)

    def test_alternatives_cli_returns_scoped_choices_and_rejects_unknown_id(self):
        command=[sys.executable,str(SKILL/'scripts/library.py'),'alternatives','--skill']
        p=subprocess.run(command+['text-to-speech'],capture_output=True,text=True,encoding='utf-8')
        self.assertEqual(p.returncode,0,p.stderr)
        result=json.loads(p.stdout)
        self.assertEqual([x['id'] for x in result['free_alternatives']],['local-speech'])
        self.assertEqual(result['free_alternatives'][0]['for_skills'],['text-to-speech'])
        p=subprocess.run(command+['unknown-id'],capture_output=True,text=True,encoding='utf-8')
        self.assertEqual(p.returncode,2)
        self.assertEqual(json.loads(p.stderr)['state'],'blocked')


if __name__=='__main__':unittest.main()
