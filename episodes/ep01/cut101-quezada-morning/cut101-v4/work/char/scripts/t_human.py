import bpy, sys, addon_utils
import importlib
mods=[m.__name__ for m in addon_utils.modules()]
print([m for m in mods if 'mpfb' in m])
