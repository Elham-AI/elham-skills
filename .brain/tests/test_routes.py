from pathlib import Path
import sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'.brain/scripts'))
from brain_governance import validate_route,session_context
class RouteIntegrationTests(unittest.TestCase):
    def test_actual_project_route_and_both_entrypoints(self):
        self.assertEqual(validate_route(ROOT),[])
        self.assertEqual({r['role'] for r in session_context(ROOT)},{'developer_vault','project_vault'})
    def test_root_instructions_require_the_brain(self):
        text=(ROOT/'AGENTS.md').read_text(encoding='utf-8-sig')
        self.assertEqual(text.count('<!-- knowledge-brain:start -->'),1)
        self.assertIn('skill-first',text)
        self.assertNotIn('C:'+chr(92)+'Personal-Notes',text)

    def test_onboarding_routes_and_sync_contract(self):
        import json
        route=json.loads((ROOT/'.brain.json').read_text(encoding='utf-8-sig'))
        for role in ('developer','project'):
            vault=Path(route[role+'_vault']).expanduser()
            self.assertTrue((vault/route[role+'_onboarding']).is_file())
        text=(ROOT/'AGENTS.md').read_text(encoding='utf-8-sig')
        self.assertIn('always pull brains before reading and push brains after writing',text.lower())
        self.assertIn(route['project_onboarding'],text)
        self.assertIn(route['developer_onboarding'],text)

if __name__=='__main__':unittest.main()
