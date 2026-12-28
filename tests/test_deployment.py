import os
import unittest
from unittest.mock import patch

import groq
from streamlit.testing.v1 import AppTest

from utils.llm import call_llama


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, GROQ_API_KEY="", AI_PROVIDER="ollama",
                         admin_password="", candidate_password="")
        env.start()
        self.addCleanup(env.stop)

    def login(self, user, password):
        app = AppTest.from_file("main.py", default_timeout=30).run()
        app.text_input[0].set_value(user)
        app.text_input[1].set_value(password)
        app.button[0].click().run()
        self.assertFalse(app.exception)
        return app

    def test_no_public_passwords(self):
        self.assertTrue(self.login("admin", "admin123").error)
        self.assertTrue(self.login("Riya Sharma", "candidate123").error)

    def test_roles(self):
        os.environ.update(admin_password="test-admin", candidate_password="test-candidate")
        self.assertEqual(self.login("admin", "test-admin").session_state["user_role"], "HR")
        self.assertEqual(self.login("Riya Sharma", "test-candidate").session_state["user_role"], "Candidate")
        self.assertTrue(self.login("admin", "test-candidate").error)

    @patch("utils.llm.requests.post")
    @patch("utils.llm.groq.Groq")
    def test_groq(self, client, post):
        os.environ.pop("AI_PROVIDER")
        os.environ.update(GROQ_API_KEY="fake", GROQ_MODEL="test-model")
        create = client.return_value.__enter__.return_value.chat.completions.create
        create.return_value.choices.__getitem__.return_value.message.content = " ok "
        self.assertEqual(call_llama([]), ("ok", None))
        self.assertEqual(create.call_args.kwargs["model"], "test-model")
        create.side_effect = groq.APIError("fake secret", request=None, body=None)
        self.assertNotIn("fake", call_llama([])[1])
        post.assert_not_called()

    @patch("utils.llm.requests.post")
    def test_local_override_and_missing_key(self, post):
        os.environ["GROQ_API_KEY"] = "fake"
        post.return_value.json.return_value = {"message": {"content": "ok"}}
        self.assertEqual(call_llama([], model="local"), ("ok", None))
        os.environ.update(AI_PROVIDER="groq", GROQ_API_KEY="")
        self.assertIn("GROQ_API_KEY", call_llama([])[1])
        post.assert_called_once()
