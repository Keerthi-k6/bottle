import unittest
import warnings

import bottle


class TestFapwsServerDeprecation(unittest.TestCase):
    def test_run_emits_deprecation_warning_without_error(self):
        """ FapwsServer.run() must call depr() with all required arguments. """
        server = bottle.FapwsServer()
        try:
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                try:
                    server.run(lambda environ, start_response: [])
                except ImportError:
                    pass  # fapws3 is not installed; that is fine here.
        except TypeError as exc:
            self.fail("expected FapwsServer.run() to emit a DeprecationWarning, "
                      "got %s: %s" % (type(exc).__name__, exc))
        self.assertTrue(
            any(issubclass(w.category, DeprecationWarning) for w in caught),
            "expected a DeprecationWarning from FapwsServer.run(), got none")


if __name__ == '__main__':
    unittest.main()
