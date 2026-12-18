"""Run a Blender -P script with the bpy Python module instead of the Blender binary.
Used by tools/bg/blender_via_bpy.sh. Same argv contract: script sees sys.argv with '--' then its args."""
import sys, runpy
script = sys.argv[1]
rest = sys.argv[2:]
sys.argv = ["blender", "--"] + (rest[1:] if rest and rest[0] == "--" else rest)
import bpy  # noqa: F401  (loads Blender in-process)
runpy.run_path(script, run_name="__main__")
