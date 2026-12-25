from pythonforandroid.recipe import PyProjectRecipe


class PyfastnoiseliteLedfxRecipe(PyProjectRecipe):
    name = "pyfastnoiselite-ledfx"
    version = "v0.0.10"
    url = "git+https://github.com/LedFx/pyfastnoiselite-ledfx"

    depends = ["numpy"]
    hostpython_prerequisites = [
        "Cython~=3.1.2",
        "setuptools>=80",
        "setuptools-scm>=8",
    ]
    extra_build_args = ["--no-isolation"]


recipe = PyfastnoiseliteLedfxRecipe()
