from pythonforandroid.recipe import MesonRecipe


class AubioLedfxRecipe(MesonRecipe):

    meson_version = "1.9.1"

    version = "v0.4.11"
    url = "https://github.com/ledfx/aubio-ledfx/archive/{version}.zip"
    depends = ["numpy"]
    extra_build_args = ["--no-isolation"]

    def get_recipe_meson_options(self, arch):
        options = super().get_recipe_meson_options(arch)
        target_python = self.ctx.python_recipe.python_exe
        options["binaries"]["python"] = target_python
        options["binaries"]["python3"] = target_python
        return options


recipe = AubioLedfxRecipe()
