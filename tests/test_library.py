import copy
import importlib.util
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/video-library-skills'
spec = importlib.util.spec_from_file_location('library', SKILL / 'scripts/library.py')
lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lib)


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.catalog = lib.read_json(SKILL / 'catalog.json')
        self.profiles = lib.read_json(SKILL / 'runtimes.json')['profiles']

    def fake_skill(self, base, text='original'):
        p = base / 'example'
        p.mkdir(parents=True)
        (p / 'SKILL.md').write_text('---\nname: example\ndescription: example\n---\n' + text)
        (p / 'references').mkdir()
        (p / 'references' / 'guide.md').write_text('Resource text')
        return p

    def candidate(self):
        e = copy.deepcopy(self.catalog['entries'][0])
        source_dir=self.fake_skill(self.root/'staged')
        e.update(id='example', name='example', guide='references/skills/example.md',status='local-reference',
                 source={'repo':None,'path':None,'commit':None,'skill_sha256':None},
                 submission={'local_path':str(source_dir)})
        p = self.root / e['guide']; p.parent.mkdir(parents=True)
        p.write_text('A complete integration guide with concrete input, output and acceptance.\n' * 15)
        c = self.root / 'candidate.json'; lib.write_json(c,e)
        cat = self.root / 'catalog.json'; lib.write_json(cat,{'schema_version':1,'entries':[],'workflows':{}})
        return c, cat

    def accepted_review(self, c, cat):
        review = lib.intake(c, lib.read_json(cat), self.root, self.profiles)
        review.update(decision='accept', reviewer='test-reviewer')
        review['checks'] = {k:'Observed synthetic fixture evidence for ' + k for k in lib.REVIEW_FIELDS}
        r = self.root / 'review.json'; lib.write_json(r,review)
        return r

    def test_seed_valid_and_complete(self):
        lib.validate_catalog(self.catalog,SKILL,self.profiles)
        self.assertEqual(len(self.catalog['entries']),50)
        verified = [e for e in self.catalog['entries'] if e['runtime_verified']]
        self.assertEqual([e['id'] for e in verified], ['ffmpeg-skill'])
        self.assertEqual(verified[0]['runtime_evidence']['source_commit'], verified[0]['source']['commit'])
        self.assertTrue(verified[0]['runtime_evidence']['scope'])
        self.assertTrue(verified[0]['runtime_evidence']['not_tested'])

    def test_packaged_markdown_links_resolve(self):
        for path in SKILL.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
                if target.startswith(('https://','http://','#')):
                    continue
                self.assertTrue((path.parent/target.split('#')[0]).exists(),str(path)+': '+target)

    def test_local_edit_does_not_require_web_app_or_cloud(self):
        r = lib.route(self.catalog,'',workflow='local-edit',offline=True)
        self.assertEqual([x['id'] for x in r['matches']],['ffmpeg-skill'])
        self.assertEqual(r['matches'][0]['profiles'],['ffmpeg'])
        self.assertFalse(r['matches'][0]['excluded'])

    def test_offline_cloud_candidates_are_excluded(self):
        r = lib.route(self.catalog,'',workflow='avatar',offline=True)
        self.assertTrue(all(x['excluded'] for x in r['matches'] if x['id'].startswith('heygen')))

    def test_unknown_request_has_no_default_engine(self):
        self.assertEqual(lib.route(self.catalog,'unmatched-12345')['matches'],[])
        with self.assertRaises(ValueError): lib.route(self.catalog,'',workflow='typo')

    def test_routing_never_reports_unchecked_installations_as_missing(self):
        r=lib.route(self.catalog,'',workflow='local-edit')
        self.assertIsNone(r['matches'][0]['installed_copies'])
        self.assertFalse(r['matches'][0]['installation_checked'])
        r=lib.route(self.catalog,'',workflow='local-edit',roots=[self.root])
        self.assertEqual(r['matches'][0]['installed_copies'],0)
        self.assertTrue(r['matches'][0]['installation_checked'])

    def test_duplicate_installations_block_lock(self):
        a=self.fake_skill(self.root/'a'); b=self.fake_skill(self.root/'b')
        entry=copy.deepcopy(self.catalog['entries'][0]); entry.update(id='example',name='example')
        cat={'entries':[entry]}
        self.assertEqual(lib.audit(cat,[a.parent,b.parent])['skills'][0]['state'],'conflict')
        with self.assertRaises(ValueError): lib.make_lock(cat,['example'],[a.parent,b.parent],self.profiles)

    def test_reference_change_is_detected_not_only_skill_version(self):
        p=self.fake_skill(self.root)
        before=lib.fingerprint(p)
        lock={'schema_version':1,'skills':[{'id':'example','path':str(p),**before}]}
        self.assertTrue(lib.verify_lock(lock)['pass'])
        (p/'references/guide.md').write_text('Changed resource')
        self.assertFalse(lib.verify_lock(lock)['pass'])

    def test_failed_network_is_unknown_and_does_not_modify_catalog(self):
        before=copy.deepcopy(self.catalog)
        def fail(_): raise URLError('offline')
        r=lib.updates(self.catalog,['ffmpeg-skill'],fetch=fail)
        self.assertEqual(r['skills'][0]['state'],'unknown')
        self.assertEqual(self.catalog,before)

    def test_same_remote_commit_is_repository_unchanged(self):
        e=next(x for x in self.catalog['entries'] if x['id']=='ffmpeg-skill')
        def fetch(path):
            return {'sha':e['source']['commit']} if '/commits/' in path else {'default_branch':'main','archived':False}
        self.assertEqual(lib.updates(self.catalog,['ffmpeg-skill'],fetch)['skills'][0]['state'],'repository-unchanged')

    def test_install_plan_retains_exact_commit_and_full_root(self):
        e=next(x for x in self.catalog['entries'] if x['id']=='ffmpeg-skill')
        r=lib.install_plan(e)
        self.assertEqual(r['ref'],e['source']['commit'])
        self.assertEqual(r['skill_path'],'.')
        local=next(x for x in self.catalog['entries'] if x['status']=='local-reference')
        self.assertEqual(lib.install_plan(local)['state'],'blocked')

    def test_pending_review_preserves_catalog(self):
        c,cat=self.candidate(); review=lib.intake(c,lib.read_json(cat),self.root,self.profiles)
        r=self.root/'review.json';lib.write_json(r,review); before=cat.read_bytes()
        with self.assertRaises(ValueError): lib.admit(c,r,cat,self.root,self.profiles,True)
        self.assertEqual(cat.read_bytes(),before)

    def test_valid_review_dry_run_then_apply_and_duplicate_refusal(self):
        c,cat=self.candidate();r=self.accepted_review(c,cat);before=cat.read_bytes()
        self.assertFalse(lib.admit(c,r,cat,self.root,self.profiles)['applied'])
        self.assertEqual(cat.read_bytes(),before)
        self.assertTrue(lib.admit(c,r,cat,self.root,self.profiles,True)['applied'])
        self.assertEqual(len(lib.read_json(cat)['entries']),1)
        self.assertEqual(len(list(self.root.glob('*.bak'))),1)
        after=cat.read_bytes()
        with self.assertRaises(ValueError):lib.admit(c,r,cat,self.root,self.profiles,True)
        self.assertEqual(cat.read_bytes(),after)

    def test_candidate_and_guide_mutations_invalidate_review(self):
        for target in ('candidate','guide','source','resource'):
            with self.subTest(target=target):
                # Each mutation is rejected before touching the protected catalog.
                base=self.root/target;base.mkdir(); oldroot=self.root;self.root=base
                c,cat=self.candidate();r=self.accepted_review(c,cat);before=cat.read_bytes()
                if target=='candidate':
                    e=lib.read_json(c);e['title_fa']='Changed';lib.write_json(c,e,replace=True)
                elif target=='guide':(self.root/'references/skills/example.md').write_text('Changed guide'*100)
                elif target=='source':
                    source=Path(lib.read_json(c)['submission']['local_path'])/'SKILL.md'
                    source.write_text(source.read_text()+'\nChanged skill instructions')
                else:
                    source=Path(lib.read_json(c)['submission']['local_path'])/'references/guide.md'
                    source.write_text('Changed required resource')
                with self.assertRaises(ValueError):lib.admit(c,r,cat,self.root,self.profiles,True)
                self.assertEqual(cat.read_bytes(),before);self.root=oldroot

    def test_traversal_and_invalid_source_cannot_enter(self):
        c,cat=self.candidate(); e=lib.read_json(c)
        for key,value in [('guide','../outside.md'),('guide','C:/outside.md'),('id','../escape')]:
            bad=copy.deepcopy(e);bad[key]=value
            with self.assertRaises(ValueError):lib.validate_entry(bad,self.root,self.profiles)
        bad=copy.deepcopy(e);bad['source']['repo']='attacker/x?token=secret'
        with self.assertRaises(ValueError):lib.validate_entry(bad,self.root,self.profiles)
        bad=copy.deepcopy(e);bad['source']=None
        with self.assertRaisesRegex(ValueError,'source must be an object'):
            lib.validate_entry(bad,self.root,self.profiles)

    def test_intake_binds_embedded_dependencies_and_bytecode(self):
        c,cat=self.candidate()
        staged=Path(lib.read_json(c)['submission']['local_path'])
        resource=staged/'node_modules'/'example.js'
        resource.parent.mkdir();resource.write_text('before')
        bytecode=staged/'data.pyc';bytecode.write_bytes(b'opaque fixture')
        r=self.accepted_review(c,cat)
        resource.write_text('after')
        with self.assertRaises(ValueError):lib.admit(c,r,cat,self.root,self.profiles,True)
        resource.write_text('before');bytecode.write_bytes(b'changed opaque fixture')
        with self.assertRaises(ValueError):lib.admit(c,r,cat,self.root,self.profiles,True)

    def test_cli_runs_from_other_working_directory(self):
        p=subprocess.run([sys.executable,str(SKILL/'scripts/library.py'),'route','--workflow','preproduction'],cwd=self.root,capture_output=True,text=True,encoding='utf-8')
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout)['matches'][0]['id'],'persian-writing')

    def test_malformed_review_preserves_catalog(self):
        c,cat=self.candidate();r=self.accepted_review(c,cat);before=cat.read_bytes()
        original=lib.read_json(r)
        for malformed in ([],dict(original,checks=None)):
            lib.write_json(r,malformed,replace=True)
            with self.assertRaises(ValueError):lib.admit(c,r,cat,self.root,self.profiles,True)
            self.assertEqual(cat.read_bytes(),before)


if __name__=='__main__':unittest.main()
