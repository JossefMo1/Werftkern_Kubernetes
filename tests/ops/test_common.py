import os,pathlib,sys,tempfile,time,unittest
from unittest import mock
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'ops'))
from werftops.common import Blocked,run,read_json,canonical,atomic,lock,command_json
class CommonTests(unittest.TestCase):
 def test_timeout_kills_owned_children_and_redacts_arguments(self):
  with tempfile.TemporaryDirectory() as d:
   marker=pathlib.Path(d)/'delayed-write'
   code="import subprocess,sys,time;subprocess.Popen([sys.executable,'-c',\"import time,pathlib;time.sleep(0.6);pathlib.Path("+repr(str(marker))+ ").write_text('unsafe')\"]);time.sleep(30)"
   with self.assertRaisesRegex(Blocked,'COMMAND_TIMEOUT') as err:run([sys.executable,'-c',code,'private-argument'],timeout=0.15)
   self.assertNotIn('private-argument',str(err.exception));time.sleep(0.7)
   self.assertFalse(marker.exists())
 def test_nonzero_and_missing_binary_have_only_stable_errors(self):
  with self.assertRaises(Blocked) as err:run([sys.executable,'-c',"import sys;sys.stderr.write('secret');sys.exit(2)"])
  self.assertNotIn('secret',str(err.exception))
  with self.assertRaisesRegex(Blocked,'UNAVAILABLE'):run(['/does/not/exist'])
 def test_output_limit_terminates_owned_process_and_hides_output(self):
  with self.assertRaisesRegex(Blocked,'^COMMAND_OUTPUT_TOO_LARGE$'):
   run([sys.executable,'-c',"import sys;sys.stdout.write('x'*100000);sys.stderr.write('y'*100000)"],max_output=4096)
 def test_json_rejects_duplicates_nan_and_infinity(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'in.json'
   for data in ('{"a":1,"a":2}','{"a":NaN}','{"a":Infinity}'):
    p.write_text(data)
    with self.assertRaises(Blocked):read_json(p)
   with self.assertRaises(ValueError):canonical({'a':float('nan')})
 def test_command_json_maps_malformed_or_non_object_responses_to_blocked(self):
  for raw in (b'{not-json', b'[]', b'null', b'"status"'):
   with self.assertRaisesRegex(Blocked,'^COMMAND_JSON_INVALID$'):
    command_json(raw)
 def test_public_json_is_rejected_before_unbounded_read(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'oversized.json'
   with p.open('wb') as payload: payload.truncate(4*1024*1024+1)
   with self.assertRaisesRegex(Blocked,'^FILE_TOO_LARGE$'):read_json(p)
 def test_state_writes_and_locks_reject_symlinked_parent(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);target=root/'target';target.mkdir();link=root/'redirect';link.symlink_to(target,target_is_directory=True)
   path=link/'state'/'journal.json'
   with self.assertRaisesRegex(Blocked,'^UNSAFE_PARENT_DIRECTORY$'):atomic(path,b'{}')
   with self.assertRaisesRegex(Blocked,'^UNSAFE_PARENT_DIRECTORY$'):
    with lock(path):pass
   self.assertFalse((target/'state').exists())
