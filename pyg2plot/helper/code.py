# -*- coding: utf-8 -*-
import simplejson
import re
import datetime

# no JSON.stringigy in Python
SEP = "!!-_-____-_-!!"

class JS:
    def __init__(self, js_code: str):
        self.js_code = "%s%s%s" % (SEP, js_code, SEP)

    def replace(self, pattern: str, repl: str):
        pass


def _json_dump_default(o: object):
    pass


def json_dump_to_js(options: object):
    return re.sub(
        '"?%s"?' % SEP,
        "",
        simplejson.dumps(options, indent=2, default=_json_dump_default, ignore_nan=True)
    )
