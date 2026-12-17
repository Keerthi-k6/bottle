import sys
import types
import unittest
import warnings
from unittest import mock

import bottle


class TestDieselServer(unittest.TestCase):
    def test_run_emits_deprecation_warning(self):
        """ DieselServer.run() must warn about deprecation, not crash in depr() """
        started = []

        class FakeApp:
            def __init__(self, handler, port=None):
                started.append((handler, port))

            def run(self):
                pass

        fake = {
            'diesel': types.ModuleType('diesel'),
            'diesel.protocols': types.ModuleType('diesel.protocols'),
            'diesel.protocols.wsgi': types.ModuleType('diesel.protocols.wsgi'),
        }
        fake['diesel.protocols.wsgi'].WSGIApplication = FakeApp

        handler = object()
        server = bottle.DieselServer(port=8081)
        with mock.patch.dict(sys.modules, fake):
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                try:
                    server.run(handler)
                except Exception as exc:
                    self.fail("expected DieselServer.run() to emit a "
                              "DeprecationWarning and start the server, got "
                              "%s: %s" % (type(exc).__name__, exc))

        self.assertTrue(
            any(issubclass(w.category, DeprecationWarning) for w in caught),
            "expected a DeprecationWarning from DieselServer.run()")
        self.assertEqual([(handler, 8081)], started)


if __name__ == '__main__':
    unittest.main()
