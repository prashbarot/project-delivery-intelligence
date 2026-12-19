import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest


class ApplicationFlowTests(unittest.TestCase):
    def test_rehearsed_flow_and_result_reset(self):
        app = AppTest.from_file(
            str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=30
        ).run()
        self.assertFalse(app.exception)
        app.sidebar.radio[0].set_value("Task assessment").run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertTrue(any(m.value == "Not established" for m in app.metric))
        app.selectbox[2].set_value("P03").run()
        self.assertFalse(app.metric)
        app.button[0].click().run()
        self.assertTrue(
            any(m.value == "Supported by sample evidence" for m in app.metric)
        )
        self.assertTrue(any(m.value == "12 h/week" for m in app.metric))
        app.sidebar.radio[0].set_value("Evidence & architecture").run()
        self.assertFalse(app.exception)


if __name__ == "__main__":
    unittest.main()
