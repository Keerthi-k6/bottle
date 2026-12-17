# -*- coding: utf-8 -*-
import unittest
import warnings

import bottle


class TestDieselServerDeprecation(unittest.TestCase):
    def test_run_emits_deprecation_warning(self):
        """ DieselServer.run() must emit a DeprecationWarning, not fail in depr() """
        server = bottle.DieselServer()
        try:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                try:
                    server.run(lambda environ, start_response: [])
                except ImportError:
                    pass  # diesel is not installed; the warning is issued first
        except TypeError as exc:
            self.fail("expected DieselServer.run() to emit a DeprecationWarning, "
                      "got %s: %s" % (type(exc).__name__, exc))
        self.assertTrue(
            any(issubclass(w.category, DeprecationWarning) for w in caught),
            "expected a DeprecationWarning from DieselServer.run(), got none")


if __name__ == '__main__':
    unittest.main()
