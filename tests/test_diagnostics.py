"""Regression checks for reproduced readiness and malformed-input failures."""
import contextlib
import copy
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_library import lib, SKILL


class DiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.catalog = lib.read_json(SKILL / 'catalog.json')
        self.profiles = lib.read_json(SKILL / 'runtimes.json')['profiles']

    def test_missing_executable_is_a_real_cli_failure(self):
        env = dict(os.environ, PATH='', PYTHONUTF8='1')
        p = subprocess.run([sys.executable, str(SKILL/'scripts/library.py'), 'doctor', '--profile', 'ffmpeg'],
                           env=env, capture_output=True, text=True, encoding='utf-8')
        result = json.loads(p.stdout)
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertFalse(result['pass'])
        self.assertTrue({'ffmpeg', 'ffprobe'} <= {x['tool'] for x in result['issues']})
        self.assertFalse(result['ready_to_render'])

    def test_old_unknown_failed_and_timed_out_tools_are_not_ready(self):
        profile = {'test': {'commands':['ffmpeg'], 'required':['FFmpeg >=6.1'], 'optional':[],
                            'minimum_versions':{'ffmpeg':'6.1'}}}
        cases = [
            (subprocess.CompletedProcess([],0,'ffmpeg version 4.4',''), 'below-minimum'),
            (subprocess.CompletedProcess([],0,'ffmpeg version N-git-build',''), 'version-unknown'),
            (subprocess.CompletedProcess([],1,'ffmpeg version 9.0.1','error'), 'unusable'),
            (subprocess.TimeoutExpired('ffmpeg',10), 'unusable'),
        ]
        for response, expected in cases:
            with self.subTest(expected=expected), patch.object(lib.shutil,'which',return_value='/trusted/ffmpeg'):
                kwargs = {'side_effect': response} if isinstance(response, Exception) else {'return_value':response}
                with patch.object(lib.subprocess,'run',**kwargs):
                    result = lib.doctor(profile,['test'])
                self.assertFalse(result['pass'])
                self.assertEqual(result['issues'][0]['kind'],expected)

    def test_compatible_tools_do_not_certify_rendering_or_cloud_access(self):
        with patch.object(lib.shutil,'which',return_value='/trusted/ffmpeg'), patch.object(lib.subprocess,'run',return_value=subprocess.CompletedProcess([],0,'ffmpeg version 6.1.0','')):
            result = lib.doctor({'test':{'commands':['ffmpeg'],'required':['FFmpeg >=6.1'],'optional':[],
                                       'minimum_versions':{'ffmpeg':'6.1'}}}, ['test'])
        self.assertTrue(result['pass'])
        self.assertFalse(result['ready_to_render'])
        result = lib.doctor(self.profiles,['heygen'])
        self.assertEqual(result['tools'],[])
        self.assertFalse(result['ready_to_render'])
        self.assertIn('HeyGen account',result['profiles']['heygen']['required'])

    def test_pending_candidate_cannot_be_selected_for_execution(self):
        entry = copy.deepcopy(next(e for e in self.catalog['entries'] if e['id']=='ffmpeg-skill'))
        entry['status']='candidate'
        result = lib.route({'entries':[entry]},'ffmpeg-skill')
        self.assertTrue(result['matches'][0]['excluded'])
        self.assertEqual(result['matches'][0]['reason'],'candidate')

    def test_incomplete_inventory_retains_good_entries_without_false_absence(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);good=root/'good';good.mkdir();bad=root/'bad';bad.mkdir()
            (good/'SKILL.md').write_text('---\nname: ffmpeg-skill\ndescription: fixture\n---\n',encoding='utf-8')
            (bad/'SKILL.md').write_bytes(b'\xff\xfe\x00broken')
            result=lib.audit(self.catalog,[root])
            self.assertFalse(result['pass'])
            self.assertFalse(result['scan_complete'])
            self.assertTrue(result['inventory_issues'])
            row=next(x for x in result['skills'] if x['id']=='ffmpeg-skill')
            self.assertEqual(len(row['copies']),1)
            absent=next(x for x in result['skills'] if x['id']=='manim')
            self.assertEqual(absent['state'],'unknown')
            routed=lib.route(self.catalog,'ffmpeg-skill',roots=[root])['matches'][0]
            self.assertFalse(routed['installation_checked'])
            self.assertIsNone(routed['installed_copies'])
            with self.assertRaises(ValueError):
                lib.make_lock(self.catalog,['ffmpeg-skill'],[root],self.profiles)
            # Explicitly choosing the readable skill resolves the inventory ambiguity.
            self.assertTrue(lib.audit(self.catalog,[good])['scan_complete'])

    def test_missing_root_and_malformed_frontmatter_are_visible(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            self.assertFalse(lib.audit(self.catalog,[root/'missing'])['scan_complete'])
            self.assertFalse(lib.audit(self.catalog,[])['scan_complete'])
            p=root/'bad';p.mkdir();(p/'SKILL.md').write_text('---\nname: misleading\nNo closing delimiter',encoding='utf-8')
            result=lib.audit(self.catalog,[root])
            self.assertEqual(result['inventory_issues'][0]['kind'],'unreadable-identity')

    def test_malformed_catalog_and_runtime_shapes_have_explicit_errors(self):
        for workflows in (None, [], {'bad':None}, {'bad':{'skills':'ffmpeg-skill'}}):
            with self.subTest(workflows=workflows):
                catalog=copy.deepcopy(self.catalog);catalog['workflows']=workflows
                with self.assertRaises(ValueError):lib.validate_catalog(catalog,SKILL,self.profiles)
        for profiles in (None, [], {'bad':None}, {'bad':{'commands':['unknown-executable'],'required':[],'optional':[]}}):
            with self.subTest(profiles=profiles):
                with self.assertRaises(ValueError):lib.validate_profiles(profiles)

    def test_malformed_lock_cli_reports_json_without_traceback(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'lock.json'
            for payload in ([], {'schema_version':1,'skills':'bad'}, {'schema_version':1,'skills':[None]}):
                path.write_text(json.dumps(payload),encoding='utf-8')
                p=subprocess.run([sys.executable,str(SKILL/'scripts/library.py'),'verify-lock',str(path)],capture_output=True,text=True,encoding='utf-8')
                self.assertEqual(p.returncode,2)
                self.assertNotIn('Traceback',p.stderr)
                self.assertEqual(json.loads(p.stderr)['state'],'blocked')

    def test_unresolved_install_plan_exits_nonzero(self):
        entry=next(e for e in self.catalog['entries'] if e['status']=='local-reference')
        with contextlib.redirect_stdout(io.StringIO()) as output:
            result=lib.main(['install-plan',entry['id']])
        self.assertEqual(result,2)
        self.assertEqual(json.loads(output.getvalue())['state'],'blocked')

    def test_audit_can_focus_on_selected_skills(self):
        with tempfile.TemporaryDirectory() as folder,contextlib.redirect_stdout(io.StringIO()) as output:
            code=lib.main(['audit','--skill','ffmpeg-skill','--skills-dir',folder])
        self.assertEqual(code,0)
        self.assertEqual([x['id'] for x in json.loads(output.getvalue())['skills']],['ffmpeg-skill'])

    def test_unknown_stage_does_not_silently_return_no_matches(self):
        with self.assertRaisesRegex(ValueError,'Unknown stage'):
            lib.route(self.catalog,'',stage='mistyped-stage')

    def test_lock_ignores_absent_optional_default_root_but_not_explicit_root(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder); good=root/'skills'; child=good/'ffmpeg-skill'; child.mkdir(parents=True)
            (child/'SKILL.md').write_text('---\nname: ffmpeg-skill\ndescription: fixture\n---\n',encoding='utf-8')
            missing=root/'not-configured'; output=root/'lock.json'
            with patch.object(lib,'default_roots',return_value=[good,missing]), patch.object(lib,'doctor',return_value={'pass':True,'ready_to_render':False}):
                with contextlib.redirect_stdout(io.StringIO()):
                    code=lib.main(['lock','--skill','ffmpeg-skill','--out',str(output)])
                self.assertEqual(code,0)
                self.assertTrue(lib.verify_lock(lib.read_json(output))['pass'])
                blocked=root/'blocked.json'
                with self.assertRaisesRegex(ValueError,'inventory issues'):
                    lib.main(['lock','--skill','ffmpeg-skill','--skills-dir',str(good),'--skills-dir',str(missing),'--out',str(blocked)])
                self.assertFalse(blocked.exists())

    def test_malformed_remote_metadata_is_unknown(self):
        result=lib.updates(self.catalog,['ffmpeg-skill'],fetch=lambda _:None)
        self.assertEqual(result['skills'][0]['state'],'unknown')


if __name__=='__main__':unittest.main()
