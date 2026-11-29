import hashlib,json,pathlib,sys,tempfile,unittest
from unittest import mock
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'ops'))
from werftops import upgrade
from werftops.common import Blocked,read_json,write_json
class Upgrades(unittest.TestCase):
 def exercise(self, fail=False):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);cfg=root/'etc';cfg.mkdir();(cfg/'admin.json').write_text('{}');pkg=root/'test.deb';pkg.write_bytes(b'fixture-package');sha=hashlib.sha256(pkg.read_bytes()).hexdigest()
   manifest={'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':sha,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}
   calls=[];installed=['0.2.0~dev2']
   def runner(args,**kw):
    calls.append(args)
    if args[:3]==['werft','release','verify']:return json.dumps(manifest).encode()
    if args[:3]==['werft','status','--json']:return json.dumps({'clusterId':'a'*32}).encode()
    if args[0]=='dpkg-query':return installed[0].encode()
    if args[0]=='dpkg-deb':return ('werftkern' if args[-1]=='Package' else manifest['packageVersion']).encode()
    if args[:3]==['werft','backup','create']:pathlib.Path(args[args.index('--out')+1]).write_bytes(b'private-test-backup')
    if args[0]=='dpkg':
     if fail:raise Blocked('SIMULATED_PACKAGE_INSTALL_FAILURE')
     installed[0]=manifest['packageVersion']
    return b'{}'
   with mock.patch.object(upgrade,'ROOT',root/'var'),mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    if fail:
     with self.assertRaises(Blocked):upgrade.apply(pkg,'manifest','sig','key',manifest['version'],runner)
     journal=read_json(root/'var'/'updates'/sha/'journal.json',private=True)
     self.assertEqual(journal['phase'],'installing')
     self.assertFalse(any(a[:3]==['werft','maintenance','off'] for a in calls))
    else:
     result=upgrade.apply(pkg,'manifest','sig','key',manifest['version'],runner)
     self.assertEqual(result['phase'],'awaiting-runtime-qualification')
     self.assertFalse(any(a[:3]==['werft','maintenance','off'] for a in calls))
 def test_status_after_restart_retries_only_process_readiness_errors(self):
  calls=[]; failures=iter([Blocked("COMMAND_FAILED:werft"), Blocked("COMMAND_TIMEOUT:werft"), b'{"clusterId":"c"}'])
  sleeps=[]
  def runner(args,**kw):
   calls.append((args,kw))
   value=next(failures)
   if isinstance(value,Exception): raise value
   return value
  result=upgrade._status_after_restart(runner,timeout=5,sleeper=sleeps.append)
  self.assertEqual(result,b'{"clusterId":"c"}')
  self.assertEqual(len(calls),3)
  self.assertEqual(len(sleeps),2)

 def test_status_after_restart_does_not_retry_semantic_failures(self):
  calls=[]
  def runner(args,**kw):
   calls.append(args)
   raise Blocked("CONTROLLER_STATUS_INVALID")
  with self.assertRaisesRegex(Blocked,"^CONTROLLER_STATUS_INVALID$"):
   upgrade._status_after_restart(runner,timeout=5,sleeper=lambda _:None)
  self.assertEqual(len(calls),1)

 def test_signed_controller_update_flow_with_command_fixture(self):self.exercise()
 def test_install_failure_retains_maintenance_lock_and_journal(self):self.exercise(True)
 def test_wrong_confirmation_has_no_mutation(self):
  calls=[]
  def runner(args,**kw):calls.append(args);return json.dumps({'version':'0.2.1-dev.1'}).encode()
  with mock.patch.object(upgrade,'host_preflight',lambda:None):
   with self.assertRaises(Blocked):upgrade.apply('pkg','m','s','k','wrong',runner)
   self.assertEqual(len(calls),1)

 def test_malformed_verifier_response_is_controlled_before_manifest_access(self):
  calls=[]
  def runner(args,**kw):
   calls.append(args)
   return b'{not-json'
  with mock.patch.object(upgrade,'host_preflight',lambda:None):
   with self.assertRaisesRegex(Blocked,'^RELEASE_VERIFICATION_INVALID$'):
    upgrade.apply('pkg','m','s','k','0.2.1-dev.1',runner)
  self.assertEqual(len(calls),1)

 def test_non_object_verifier_response_is_controlled_before_manifest_access(self):
  calls=[]
  def runner(args,**kw):
   calls.append(args)
   return b'[]'
  with mock.patch.object(upgrade,'host_preflight',lambda:None):
   with self.assertRaisesRegex(Blocked,'^RELEASE_VERIFICATION_INVALID$'):
    upgrade.apply('pkg','m','s','k','0.2.1-dev.1',runner)
  self.assertEqual(len(calls),1)

 def test_unsupported_state_schema_is_rejected_at_verifier_boundary(self):
  calls=[]
  manifest={'format':'werftkern-release/v1','version':'0.2.1-dev.1',
            'packageVersion':'0.2.1~dev1','packageSha256':'a'*64,
            'stateSchema':1,'sources':['0.2.0~dev2'],'architecture':'amd64'}
  def runner(args,**kw):
   calls.append(args)
   return json.dumps(manifest).encode()
  with mock.patch.object(upgrade,'host_preflight',lambda:None):
   with self.assertRaisesRegex(Blocked,'^RELEASE_VERIFICATION_INVALID$'):
    upgrade.apply('pkg','m','s','k','0.2.1-dev.1',runner)
  self.assertEqual(len(calls),1)

 def test_malformed_source_status_is_blocked_before_staging(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);cfg=root/'etc';cfg.mkdir();(cfg/'admin.json').write_text('{}')
   pkg=root/'target.deb';pkg.write_bytes(b'fixture-package')
   manifest={'format':'werftkern-release/v1','version':'0.2.1-dev.1',
             'packageVersion':'0.2.1~dev1','packageSha256':hashlib.sha256(pkg.read_bytes()).hexdigest(),
             'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[:3]==['werft','release','verify']:return json.dumps(manifest).encode()
    if args[0]=='dpkg-query':return b'0.2.0~dev2'
    if args[0]=='dpkg-deb':return ('werftkern' if args[-1]=='Package' else manifest['packageVersion']).encode()
    if args[:3]==['werft','status','--json']:return b'{not-json'
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root/'var'),mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^SOURCE_STATUS_INVALID$'):
     upgrade.apply(pkg,'manifest','sig','key',manifest['version'],runner)
   self.assertFalse((root/'var'/'updates').exists())
   self.assertFalse(any(a[:3]==['werft','maintenance','on'] for a in calls))
 def test_recover_rejects_completed_journal_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'phase':'completed-runtime-verified'})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_PHASE_NOT_INTERRUPTED'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])

 def test_recover_rejects_invalid_services_before_external_mutation(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'phase':'installed','services':['unexpected']})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_SERVICE_NOT_ALLOWED'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])
   self.assertEqual(read_json(journal,private=True)['phase'],'installed')

 def test_recover_package_identity_mismatch_keeps_explicit_recovery_locked(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json';backup=journal.parent/'config.backup';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'c'*32}));(cfg/'admin.json').chmod(0o600)
   backup.write_bytes(b'private-test-backup')
   pkg=root/'repair.deb';pkg.write_bytes(b'fixture-repair-package');sha=hashlib.sha256(pkg.read_bytes()).hexdigest()
   operation='b'*32
   manifest={'format':'werftkern-release/v1','version':'0.2.0-dev.2','packageVersion':'0.2.0~dev2','packageSha256':sha,'stateSchema':2,'architecture':'amd64','sources':['0.2.1~dev1']}
   write_json(journal,{'format':'werftkern-host-update/v1','id':operation,'clusterId':'c'*32,'from':'0.2.0~dev2','target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']},'phase':'installed','services':['werftkern-control']})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[:3]==['werft','release','verify']:return json.dumps(manifest).encode()
    if args[0]=='dpkg-query':return b'0.2.1~dev1'
    if args[:3]==['werft','maintenance','on']:return b'{}'
    if args[0]=='dpkg-deb':
     return (b'not-werftkern' if args[-1]=='Package' else manifest['packageVersion'].encode())
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root/'var'),mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_PACKAGE_IDENTITY_MISMATCH'):
     upgrade.recover(journal,pkg,'manifest','sig','key',operation,runner)
   persisted=read_json(journal,private=True)
   self.assertEqual(persisted['phase'],'explicit-recovery')
   self.assertTrue(any(a[:3]==['werft','maintenance','on'] for a in calls))
   self.assertFalse(any(a[:2]==['systemctl','stop'] or a[:2]==['systemctl','start'] for a in calls))
   self.assertFalse(any(a[0]=='dpkg' for a in calls))

 def test_recover_rejects_journal_from_different_controller_before_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'d'*32}));(cfg/'admin.json').chmod(0o600)
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'phase':'installed','services':[]})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_CLUSTER_ID_MISMATCH'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])

 def test_recover_rejects_malformed_target_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'c'*32}));(cfg/'admin.json').chmod(0o600)
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'phase':'installed','services':[],'target':{'version':'not-a-version','packageVersion':'0.2.1~dev1','stateSchema':2}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_TARGET_INVALID'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])

 def test_recover_rejects_unsupported_state_schema_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'c'*32}));(cfg/'admin.json').chmod(0o600)
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'phase':'installed','services':[],'target':{'version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','stateSchema':1}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_TARGET_INVALID'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])

 def test_finish_rejects_missing_target_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'from':'0.2.0~dev2','phase':'awaiting-runtime-qualification','services':[]})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_TARGET_INVALID'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])

 def test_finish_rejects_malformed_target_version_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'from':'0.2.0~dev2','phase':'awaiting-runtime-qualification','services':[],'target':{'version':'not-a-version','packageVersion':'0.2.1~dev1','stateSchema':2}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_TARGET_INVALID'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])

 def test_finish_rejects_malformed_cluster_id_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'not-a-cluster','phase':'awaiting-runtime-qualification','services':[],'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_CLUSTER_ID_INVALID'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])

 def test_finish_rejects_mixed_controller_health_before_runtime_mutation(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'from':'0.2.0~dev2','phase':'awaiting-runtime-qualification','services':[],'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[0]=='dpkg-query':return b'0.2.1~dev1'
    if args[:2]==['werft','version']:return b'Werftkern 0.2.1-dev.1\n'
    if args[:2]==['werft','health']:
     return json.dumps({'clusterId':'c'*32,'controllers':[
      {'status':'ready','clusterId':'c'*32,'version':'0.2.1-dev.1','stateSchema':2},
      {'status':'ready','clusterId':'c'*32,'version':'0.2.1-dev.0','stateSchema':2},
     ]}).encode()
    if args[:3]==['werft','maintenance','off']:raise AssertionError('unlock must not run')
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'CONTROLLER_TARGET_NOT_VERIFIED'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(read_json(journal,private=True)['phase'],'awaiting-runtime-qualification')
   self.assertFalse(any(a[:3]==['werft','maintenance','off'] for a in calls))

 def test_finish_rejects_maintenance_owner_change_between_observations(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal';owners=iter(['b'*32,'f'*32])
   write_json(journal,{'format':'werftkern-host-update/v1','id':'b'*32,'clusterId':'c'*32,'from':'0.2.0~dev2','phase':'awaiting-runtime-qualification','services':[],'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[0]=='dpkg-query':return b'0.2.1~dev1'
    if args[:2]==['werft','version']:return b'Werftkern 0.2.1-dev.1\n'
    if args[:2]==['werft','health']:
     return json.dumps({'clusterId':'c'*32,'controllers':[{'status':'ready','clusterId':'c'*32,'version':'0.2.1-dev.1','stateSchema':2}]}).encode()
    if args[:3]==['werft','status','--json']:
     return json.dumps({'clusterId':'c'*32,'maintenanceId':next(owners)}).encode()
    if args[:3]==['werft','maintenance','off']:raise AssertionError('unlock must not run')
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None),mock.patch.object(upgrade.readiness,'check',return_value={'node':1}),mock.patch.object(upgrade.readiness,'advanced'):
    with self.assertRaisesRegex(Blocked,'UPDATE_MAINTENANCE_OWNER_CHANGED'):
     upgrade.finish(journal,'b'*32,runner,lambda _:None)
   self.assertEqual(len([a for a in calls if a[:3]==['werft','status','--json']]),2)
   self.assertEqual(read_json(journal,private=True)['phase'],'awaiting-runtime-qualification')
   self.assertFalse(any(a[:3]==['werft','maintenance','off'] for a in calls))

 def test_finish_rejects_missing_source_version_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'phase':'awaiting-runtime-qualification','services':[],'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'RECOVERY_SOURCE_VERSION_INVALID'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])

 def test_finish_rejects_missing_service_allowlist_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'phase':'awaiting-runtime-qualification','target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^RECOVERY_SERVICE_LIST_INVALID$'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])


 def test_recover_rejects_incomplete_target_manifest_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'c'*32}));(cfg/'admin.json').chmod(0o600)
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,'from':'0.2.0~dev2','phase':'installed','services':[],'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1','stateSchema':2,'architecture':'amd64'}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^RECOVERY_TARGET_INVALID$'):
     upgrade.recover(journal,'pkg','manifest','sig','key','a'*32,runner)
   self.assertEqual(calls,[])
   self.assertEqual(read_json(journal,private=True)['phase'],'installed')


 def test_apply_rejects_noop_target_before_staging(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);cfg=root/'etc';cfg.mkdir()
   pkg=root/'target.deb';pkg.write_bytes(b'fixture-package')
   manifest={'format':'werftkern-release/v1','version':'0.2.0-dev.2',
             'packageVersion':'0.2.0~dev2','packageSha256':hashlib.sha256(pkg.read_bytes()).hexdigest(),
             'stateSchema':2,'architecture':'amd64','sources':['0.2.0~dev2']}
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[:3]==['werft','release','verify']:return json.dumps(manifest).encode()
    if args[0]=='dpkg-query':return b'0.2.0~dev2'
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root/'var'),mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^UPGRADE_TARGET_VERSION_UNCHANGED$'):
     upgrade.apply(pkg,'manifest','sig','key',manifest['version'],runner)
   self.assertFalse((root/'var').exists())
   self.assertFalse(any(a[:3]==['werft','maintenance','on'] for a in calls))

 def test_recover_rejects_unexpected_installed_version_before_mutation(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal.json';backup=root/'config.backup';cfg=root/'etc';cfg.mkdir()
   (cfg/'admin.json').write_text(json.dumps({'clusterId':'c'*32}));(cfg/'admin.json').chmod(0o600)
   backup.write_bytes(b'private-test-backup')
   pkg=root/'repair.deb';pkg.write_bytes(b'fixture-repair-package')
   manifest={'format':'werftkern-release/v1','version':'0.2.0-dev.2',
             'packageVersion':'0.2.0~dev2','packageSha256':hashlib.sha256(pkg.read_bytes()).hexdigest(),
             'stateSchema':2,'architecture':'amd64','sources':['0.2.9~dev9']}
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,
                       'from':'0.2.0~dev2','phase':'installed','services':[],
                       'target':{'format':'werftkern-release/v1','version':'0.2.1-dev.1',
                                 'packageVersion':'0.2.1~dev1','packageSha256':'a'*64,
                                 'stateSchema':2,'architecture':'amd64',
                                 'sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    if args[:3]==['werft','release','verify']:return json.dumps(manifest).encode()
    if args[0]=='dpkg-query':return b'0.2.9~dev9'
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root/'var'),mock.patch.object(upgrade,'CONFIG',cfg),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^RECOVERY_INSTALLED_VERSION_UNEXPECTED$'):
     upgrade.recover(journal,pkg,'manifest','sig','key','a'*32,runner)
   self.assertEqual(read_json(journal,private=True)['phase'],'installed')
   self.assertFalse(any(a[:3]==['werft','maintenance','on'] for a in calls))

 def test_finish_rejects_noop_journal_transition_before_external_commands(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);journal=root/'journal'
   write_json(journal,{'format':'werftkern-host-update/v1','id':'a'*32,'clusterId':'c'*32,
                       'from':'0.2.1~dev1','phase':'awaiting-runtime-qualification',
                       'services':[],'target':{'format':'werftkern-release/v1',
                       'version':'0.2.1-dev.1','packageVersion':'0.2.1~dev1',
                       'packageSha256':'a'*64,'stateSchema':2,'architecture':'amd64',
                       'sources':['0.2.0~dev2']}})
   calls=[]
   def runner(args,**kw):
    calls.append(args)
    raise AssertionError(args)
   with mock.patch.object(upgrade,'ROOT',root),mock.patch.object(upgrade,'host_preflight',lambda:None):
    with self.assertRaisesRegex(Blocked,'^RECOVERY_TARGET_VERSION_UNCHANGED$'):
     upgrade.finish(journal,'a'*32,runner,lambda _:None)
   self.assertEqual(calls,[])

 def test_verifier_rejects_duplicate_source_versions(self):
  manifest={'format':'werftkern-release/v1','version':'0.2.1-dev.1',
            'packageVersion':'0.2.1~dev1','packageSha256':'a'*64,
            'stateSchema':2,'architecture':'amd64',
            'sources':['0.2.0~dev2','0.2.0~dev2']}
  calls=[]
  def runner(args,**kw):
   calls.append(args)
   return json.dumps(manifest).encode()
  with mock.patch.object(upgrade,'host_preflight',lambda:None):
   with self.assertRaisesRegex(Blocked,'^RELEASE_VERIFICATION_INVALID$'):
    upgrade.apply('pkg','manifest','sig','key',manifest['version'],runner)
  self.assertEqual(len(calls),1)
