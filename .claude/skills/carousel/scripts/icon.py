"""Print one of the website's 3D icons as SVG. Usage: python3 icon.py chat|spark|calendar|chart|calc|phone-tools... (no name lists them)"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../_tools'))
import tool_icons as t
allicons = {**{k.strip('./').replace('/', ''): v for k, v in t.ICONS.items()}, **t.TOPIC_ICONS}
print(allicons[sys.argv[1]] if len(sys.argv) > 1 else '\n'.join(allicons))
